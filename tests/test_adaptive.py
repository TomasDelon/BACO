"""Adaptive integration tests with isolated SQLite and transport-only fragments."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
import uuid

from server.app import create_app
from server.db import Database, canonical, load_content, restore_to_new
from server.scheduling import DEFAULT_POLICY
from server.adaptive import parse_number, expected_fragment_digests
from test_backend import fixture_content

ROOT = Path(__file__).resolve().parents[1]
OLD_TABLES = ('catalog_items','exercise_state','card_state','mark_events','review_attempts','mutation_receipts','settings','settings_events','content_events')


def fixture_paths(root, count=3):
    modules, activities, fragments = [], [], {}
    for n in range(count):
        mid = f'module:test{n}'
        ids = []
        for kind, suffix in [('worked','worked'),('guided','guided'),('independent','a'),('independent','b'),('transfer','transfer')]:
            key = f'practice:test{n}:{suffix}'
            ids.append(key)
            item = {'id':key,'module_id':mid,'kind':kind,'competency_ids':['competency:project'],
                    'front_blocks':[{'type':'paragraph','text':'Transport fixture question.'}],
                    'back_blocks':[{'type':'paragraph','text':'Transport fixture answer.'}],
                    'hints':[[{'type':'paragraph','text':'Transport fixture hint.'}]]*3,
                    'complexity':5,'complexity_rationale':'Fixture only.', 'rubric':['Fixture criterion'],
                    'source_refs':[{'page':'cours','anchor':'cours-t54'}], 'revision':'1', 'answer_spec':None}
            if suffix == 'a':
                item['answer_spec']={'kind':'number','values':['1/3'],'tolerance':0}
            if suffix == 'b':
                item['answer_spec']={'kind':'choice','options':[{'id':'a','blocks':[{'type':'paragraph','source':'Option A'}]},{'id':'b','blocks':[{'type':'paragraph','source':'Option B'}]}],'correct':'b'}
            activities.append(item)
            fragments[key]={'front_html':'<p>QUESTION '+key+'</p>','back_html':'<p>SECRET ANSWER '+key+'</p>',
                            'hint_html':['<p>SECRET HINT 1</p>','<p>SECRET HINT 2</p>','<p>SECRET HINT 3</p>'],
                            'options':[{'id':'a','html':'<p>Option A</p>'},{'id':'b','html':'<p>Option B</p>'}] if suffix=='b' else [],
                            'source_links':[{'href':'cours.html#cours-t54','label':'Cours'}], 'source_digests':expected_fragment_digests(item)}
        modules.append({'id':mid,'title':'Module '+str(n),'competency_id':'competency:project',
                        'prerequisite_knowledge_ids':['knowledge:projection'],'course_anchor_ids':['cours-t54'],
                        'source_refs':[{'page':'cours','anchor':'cours-t54'}], 'activity_ids':ids})
    doc={'schema_version':1,'revision':'2.1.0','modules':modules,'activities':activities}
    (root/'content/learning/paths.json').write_text(json.dumps(doc))
    (root/'assets/learning/practice-fragments.json').write_text(json.dumps(fragments))
    (root/'assets/learning/hints-fragments.json').write_text(json.dumps({'td4:e12:q4:c':['<p>TD HINT</p>']*3}))
    return doc


class AdaptiveTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='baco-adaptive-tests-')
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'project';self.root.mkdir()
        fixture_content(self.root)
        self.paths=fixture_paths(self.root)
        self.data=Path(self.temp.name)/'data'
        self.time=datetime(2026,11,27,12,tzinfo=timezone.utc)
        self.reload()

    def reload(self):
        self.app=create_app(self.root,self.data,clock=lambda:self.time,testing=True,fuzzing=False)
        self.client=self.app.test_client();self.db=self.app.config['BACO_DB']
        token=self.client.get('/api/v1/bootstrap').get_json()['mutation_token']
        self.headers={'X-BACO-Token':token,'Origin':'http://localhost'}

    def post(self,path,data,code=200):
        payload={'mutation_id':str(uuid.uuid4()),**data}
        response=self.client.post('/api/v1/study/'+path,json=payload,headers=self.headers)
        self.assertEqual(response.status_code,code,response.get_json())
        return response.get_json()

    def start(self,mode='practice',module='module:test0'):
        data={'mode':mode}
        if mode=='practice':data['module_id']=module
        return self.post('sessions',data)

    def act(self,s,action,code=200,**extra):
        return self.post('sessions/'+s['session_id']+'/'+action,{'expected_version':s['version'],**extra},code)

    def finish_current(self,s,rating='green',answer=None):
        current=s['current']
        if answer is not None:s=self.act(s,'check',answer=answer)
        elif not current['revealed']:s=self.act(s,'reveal')
        if current['kind']=='worked':rating='viewed'
        return self.act(s,'answer',rating=rating)

    def reach(self,s,suffix):
        while not s['current']['id'].endswith(':'+suffix):
            s=self.finish_current(s,answer='1/3' if s['current']['id'].endswith(':a') else 'b' if s['current']['id'].endswith(':b') else None)
        return s

    def rows(self,table):
        with self.db.connection() as c:return [dict(r) for r in c.execute('SELECT * FROM '+table)]

    def test_fronts_never_expose_answers_hints_or_source(self):
        s=self.start()
        raw=json.dumps(s)
        for secret in ['SECRET ANSWER','SECRET HINT','source_links','rubric','correct','values']:
            self.assertNotIn(secret,raw)
        self.assertEqual(self.client.get('/assets/learning/practice-fragments.json').status_code,404)
        self.assertEqual(self.client.get('/content/learning/paths.json').status_code,404)

    def test_gets_do_not_write_and_session_resumes_across_restart(self):
        s=self.start();s=self.act(s,'hint')
        before=self.db.export()
        for endpoint in ('overview','analytics','sessions/'+s['session_id'],'hints/td4:e12:q4:c?level=1'):
            self.assertEqual(self.client.get('/api/v1/study/'+endpoint).status_code,200)
        self.assertEqual(self.db.export(),before)
        self.reload()
        resumed=self.start()
        self.assertEqual(resumed['session_id'],s['session_id'])
        self.assertEqual(resumed['current']['hint_count'],1)
        self.assertEqual(self.rows('practice_attempts'),[])

    def test_uuid_replay_and_stale_session_tabs(self):
        payload={'mode':'practice','module_id':'module:test0','mutation_id':str(uuid.uuid4())}
        a=self.post('sessions',payload);b=self.post('sessions',payload)
        self.assertEqual(a,b)
        self.assertEqual(len(self.rows('study_sessions')),1)
        s=self.act(a,'hint')
        self.act(a,'reveal',409)
        self.post('sessions',{**payload,'module_id':'module:test1'},409)
        self.assertEqual(s['version'],2)

    def test_exact_numeric_check_and_wrong_answer_override(self):
        s=self.reach(self.start(),'a')
        s=self.act(s,'check',answer='2/6')
        self.assertTrue(s['current']['checked']['correct'])
        self.assertIn('SECRET ANSWER',s['current']['back_html'])
        s=self.act(s,'answer',rating='green')
        self.assertTrue(s['last_result']['qualified'])
        self.assertEqual(s['last_result']['assessment'],'machine_checked')
        s=self.act(s,'check',answer='a')
        self.assertFalse(s['current']['checked']['correct'])
        s=self.act(s,'answer',rating='green')
        self.assertEqual(s['last_result']['rating'],'red')
        self.assertFalse(s['last_result']['qualified'])

    def test_hint_assistance_persists_and_prevents_mastery(self):
        s=self.reach(self.start(),'a');s=self.act(s,'hint')
        self.reload();s=self.client.get('/api/v1/study/sessions/'+s['session_id']).get_json()
        s=self.act(s,'check',answer='1/3');s=self.act(s,'answer',rating='green')
        self.assertTrue(s['last_result']['assisted'])
        self.assertEqual(s['last_result']['rating'],'orange')
        self.assertFalse(s['last_result']['qualified'])

    def test_manual_reveal_cannot_bypass_objective_check(self):
        s=self.reach(self.start(),'a');s=self.finish_current(s)
        self.assertEqual(s['last_result']['rating'],'orange')
        self.assertFalse(s['last_result']['qualified'])

    def test_other_session_ungraded_reveal_is_assisted_after_close_and_restart(self):
        first=self.reach(self.start(),'a')
        first=self.act(first,'reveal')
        self.act(first,'close')
        self.reload()
        second=self.start('diagnostic')
        self.assertEqual(second['current']['id'],first['current']['id'])
        second=self.act(second,'check',answer='1/3')
        self.assertTrue(second['current']['checked']['assisted'])
        second=self.act(second,'answer',rating='green')
        self.assertEqual(second['last_result']['rating'],'orange')
        self.assertFalse(second['last_result']['qualified'])
        event=json.loads(self.rows('practice_attempts')[-1]['data_json'])
        self.assertTrue(event['cross_session_exposure'])
        self.time += timedelta(hours=25)
        third=self.reach(self.start(),'a')
        third=self.finish_current(third,answer='1/3')
        self.assertFalse(third['last_result']['assisted'])
        self.assertTrue(third['last_result']['qualified'])

    def test_evening_exposure_does_not_penalize_next_morning_due_exercise(self):
        key='td4:e12:q4:c'
        self.time=datetime(2026,11,26,21,tzinfo=timezone.utc)
        self.db.mark(key,{'status':'red','expected_version':0,'mutation_id':str(uuid.uuid4())})
        self.time=datetime(2026,11,27,22,30,tzinfo=timezone.utc)
        first=self.start('daily')
        self.assertEqual(first['current']['id'],key)
        first=self.act(first,'reveal');self.act(first,'close')
        self.time=datetime(2026,11,28,7,tzinfo=timezone.utc)
        second=self.start('daily')
        self.assertEqual(second['current']['id'],key)
        second=self.finish_current(second)
        self.assertFalse(second['last_result']['assisted'])
        self.assertEqual(second['last_result']['rating'],'green')
        self.assertEqual(second['last_result']['qualifying_count'],1)

    def test_completed_fsrs_review_can_return_minutes_later_without_assistance(self):
        first=self.start('daily')
        self.assertEqual(first['current']['source'],'legacy')
        self.assertEqual(first['current']['type'],'card')
        key=first['current']['id']
        first=self.finish_current(first,rating=1)
        if first['status']=='active':self.act(first,'close')
        self.time+=timedelta(minutes=2)
        second=self.start('daily')
        self.assertEqual(second['current']['id'],key)
        second=self.finish_current(second,rating=3)
        self.assertFalse(second['last_result']['assisted'])
        self.assertEqual(second['last_result']['rating'],'green')

    def test_other_session_hint_cannot_be_hidden_by_current_session_check(self):
        first=self.reach(self.start(),'a')
        first=self.act(first,'hint')
        second=self.start('diagnostic')
        second=self.act(second,'check',answer='1/3')
        second=self.act(second,'answer',rating='green')
        self.assertTrue(second['last_result']['assisted'])
        self.assertFalse(second['last_result']['qualified'])

    def test_own_required_reveal_preserves_independent_proof_self_assessment(self):
        s=self.reach(self.start(),'transfer')
        s=self.act(s,'reveal')
        s=self.act(s,'answer',rating='green')
        self.assertFalse(s['last_result']['assisted'])
        self.assertTrue(s['last_result']['qualified'])
        self.assertEqual(s['last_result']['assessment'],'self_report')

    def test_worked_and_guided_never_grant_independent_success(self):
        s=self.start();s=self.finish_current(s);s=self.finish_current(s)
        rows=self.rows('practice_attempts')
        self.assertEqual([r['rating'] for r in rows],['viewed','orange'])
        self.assertEqual(sum(r['qualified'] for r in rows),0)
        self.assertEqual(self.rows('review_attempts'),[])
        self.assertEqual(self.rows('card_state'),[])
        self.assertEqual(self.rows('exercise_state'),[])

    def test_profile_requires_spaced_distinct_success_and_transfer(self):
        s=self.start()
        s=self.finish_current(s);s=self.finish_current(s)
        s=self.finish_current(s,answer='1/3');s=self.finish_current(s,answer='b')
        s=self.finish_current(s)
        first=self.client.get('/api/v1/study/overview').get_json()['modules'][0]
        self.assertTrue(first['evidence']['baseline_ready'])
        self.assertFalse(first['evidence']['durable'])
        self.time+=timedelta(days=1)
        s=self.start();s=self.reach(s,'transfer');s=self.finish_current(s)
        current=self.client.get('/api/v1/study/overview').get_json()['modules'][0]
        self.assertEqual(current['status'],'independent')
        self.assertTrue(current['evidence']['transfer_success'])
        self.assertGreaterEqual(current['evidence']['spaced_days'],2)
        self.assertGreaterEqual(current['evidence']['distinct_variants'],2)
        # Neither linked recall cards nor other competencies gain evidence.
        self.assertEqual(self.rows('card_state'),[])
        self.assertEqual(self.client.get('/api/v1/study/overview').get_json()['modules'][1]['status'],'new')

    def test_early_practice_cannot_inflate_count_or_postpone_due(self):
        s=self.reach(self.start(),'a');s=self.finish_current(s,answer='1/3')
        old=next(x for x in self.rows('practice_state') if x['item_id'].endswith(':a'))
        self.act(s,'close')
        s=self.reach(self.start(),'a');s=self.finish_current(s,answer='1/3')
        new=next(x for x in self.rows('practice_state') if x['item_id'].endswith(':a'))
        self.assertEqual(new['qualifying_count'],old['qualifying_count'])
        self.assertLessEqual(new['due'],old['due'])
        self.assertFalse(s['last_result']['qualified'])

    def test_failure_inserts_bounded_specific_remediation(self):
        s=self.reach(self.start(),'a');s=self.finish_current(s,answer='0')
        self.assertEqual(s['current']['id'],'practice:test0:worked')
        self.assertLessEqual(s['total'],7)
        self.assertEqual(len(self.rows('practice_attempts')),3)
        self.assertEqual(self.rows('review_attempts'),[])

    def test_cumulative_only_previously_introduced_material(self):
        empty=self.start('cumulative')
        self.assertEqual(empty['status'],'completed')
        s=self.start();s=self.finish_current(s)
        cumulative=self.start('cumulative')
        self.assertEqual(cumulative['total'],1)
        self.assertEqual(cumulative['current']['module_id'],'module:test0')
        diagnostic=self.start('diagnostic')
        self.assertEqual(diagnostic['total'],3)
        self.assertTrue(diagnostic['current']['id'].endswith(':a'))

    def test_feedback_is_private_descriptive_and_idempotent(self):
        before=len(self.rows('practice_attempts'))
        data={'item_id':'practice:test0:a','kind':'unclear','note':'<script>personal note</script>','mutation_id':str(uuid.uuid4())}
        self.post('feedback',data);self.post('feedback',data)
        self.assertEqual(len(self.rows('content_feedback')),1)
        self.assertEqual(len(self.rows('practice_attempts')),before)
        analytics=self.client.get('/api/v1/study/analytics').get_json()
        self.assertEqual(analytics['repeated_difficulty'],[])
        self.assertEqual(analytics['feedback'][0]['note'],data['note'])

    def test_atomic_failure_rolls_back_attempt_cursor_and_receipt(self):
        s=self.reach(self.start(),'a');s=self.act(s,'check',answer='1/3')
        before=self.db.export()
        self.db.fault_hook=lambda point: (_ for _ in ()).throw(sqlite3.OperationalError('fixture fault')) if point=='after_practice_history' else None
        self.act(s,'answer',503,rating='green')
        self.assertEqual(self.db.export(),before)
        self.db.fault_hook=None
        result=self.act(s,'answer',rating='green')
        self.assertTrue(result['last_result']['qualified'])

    def test_same_activity_in_two_sessions_cannot_overwrite_silently(self):
        a=self.reach(self.start(),'a')
        b=self.start('diagnostic')
        a=self.finish_current(a,answer='1/3')
        b=self.act(b,'check',answer='1/3')
        self.act(b,'answer',409,rating='green')
        self.assertEqual(sum(r['item_id']=='practice:test0:a' for r in self.rows('practice_attempts')),1)

    def test_strict_request_boundaries_and_numeric_parser(self):
        s=self.start()
        self.post('sessions/'+s['session_id']+'/reveal',{'expected_version':None},400)
        self.post('sessions',{'mode':'practice','module_id':{}},400)
        self.post('feedback',{'item_id':[],'kind':'unclear'},404)
        self.assertEqual(self.client.post('/api/v1/study/sessions',json={'mode':'daily','mutation_id':str(uuid.uuid4())}).status_code,403)
        for invalid in ['__import__("os")','NaN','Infinity','1/0','1e99999',[],True]:
            with self.assertRaises((ValueError,ZeroDivisionError)):
                parse_number(invalid)
        self.assertEqual(parse_number('0,5'),parse_number('1/2'))

    def test_daily_new_module_limit_and_no_quota_consumption_on_view(self):
        self.client.post('/api/v1/reviews',json={'item_id':'recall:test01','rating':4,'expected_version':0,'content_revision':'1','mutation_id':str(uuid.uuid4())},headers=self.headers)
        with self.db.transaction() as c:
            p=self.db.policy(c);p['new_limit']=0
            c.execute("UPDATE settings SET value_json=? WHERE key='policy'",(canonical(p),))
        s=self.start('daily')
        self.assertEqual(s['current']['id'],'practice:test0:worked')
        self.assertEqual(len(self.rows('card_state')),1)
        while s['current']:
            key=s['current']['id'];s=self.finish_current(s,answer='1/3' if key.endswith(':a') else 'b' if key.endswith(':b') else None)
        s=self.start('daily')
        while s['current']:
            self.assertEqual(s['current']['module_id'],'module:test0')
            key=s['current']['id'];s=self.finish_current(s,answer='1/3' if key.endswith(':a') else 'b' if key.endswith(':b') else None)
        s=self.start('daily')
        self.assertIsNone(s['current'])
        self.assertEqual(len(self.rows('card_state')),1)

    def test_legacy_review_and_session_cursor_commit_together(self):
        # Fill original due queue, so ordinary ratings exercise the same engine.
        for i in range(1,6):
            self.client.put(f'/api/v1/exercises/td{i}:e12:q4:c/mark',json={'status':'red','expected_version':0,'mutation_id':str(uuid.uuid4())},headers=self.headers)
        self.time+=timedelta(days=1)
        s=self.start('daily')
        self.assertEqual(s['current']['source'],'legacy')
        s=self.act(s,'reveal');before=self.db.export()
        self.db.fault_hook=lambda point: (_ for _ in ()).throw(sqlite3.OperationalError('fixture fault')) if point=='after_study_event' else None
        self.act(s,'answer',503,rating='green')
        self.assertEqual(self.db.export(),before)
        self.db.fault_hook=None;s=self.act(s,'answer',rating='green')
        self.assertEqual(len(self.rows('review_attempts')),1)
        self.assertEqual(s['index'],1)
        self.assertEqual(len(self.rows('practice_attempts')),0)

    def test_bad_practice_fragment_aborts_before_personal_data_creation(self):
        p=self.root/'assets/learning/practice-fragments.json';doc=json.loads(p.read_text())
        doc['practice:test0:a']['back_html']='<script>bad</script>';p.write_text(json.dumps(doc))
        new=Path(self.temp.name)/'new-data'
        with self.assertRaises(ValueError):create_app(self.root,new,testing=True)
        self.assertFalse(new.exists())

    def test_content_revision_preserves_history_and_invalidates_old_session(self):
        s=self.start();s=self.finish_current(s)
        before=self.rows('practice_attempts')
        path=self.root/'content/learning/paths.json';doc=json.loads(path.read_text())
        doc['activities'][0]['front_blocks'][0]['text']='Changed precise prompt.'
        path.write_text(json.dumps(doc))
        with self.assertRaises(ValueError):self.reload()
        doc['activities'][0]['revision']='2';path.write_text(json.dumps(doc))
        compiled=self.root/'assets/learning/practice-fragments.json';pieces=json.loads(compiled.read_text());pieces[doc['activities'][0]['id']]['source_digests']=expected_fragment_digests(doc['activities'][0]);compiled.write_text(json.dumps(pieces));self.reload()
        self.assertEqual(self.rows('practice_attempts'),before)
        self.assertEqual(self.client.get('/api/v1/study/sessions/'+s['session_id']).status_code,409)
        self.act(s,'close')
        self.assertTrue(list((self.data/'backups').glob('*before-practice-update*')))

    def test_frontier_uses_direct_evidence_not_exposure_or_other_module_success(self):
        overview=self.client.get('/api/v1/study/overview').get_json()
        self.assertFalse(overview['modules'][0]['available'])
        self.assertEqual(overview['modules'][0]['prerequisites_to_review'],['knowledge:projection'])
        daily=self.start('daily')
        self.assertEqual(daily['current']['source'],'legacy')
        # Correct direct recall creates readiness; mere reveal did not.
        self.assertFalse(self.client.get('/api/v1/study/overview').get_json()['modules'][0]['available'])
        self.client.post('/api/v1/reviews',json={'item_id':'recall:test01','rating':4,'expected_version':0,'content_revision':'1','mutation_id':str(uuid.uuid4())},headers=self.headers)
        overview=self.client.get('/api/v1/study/overview').get_json()
        self.assertTrue(overview['modules'][0]['available'])
        self.assertFalse(overview['modules'][0]['evidence']['baseline_ready'])

    def test_new_practice_and_cards_are_actually_interleaved(self):
        self.client.post('/api/v1/reviews',json={'item_id':'recall:test01','rating':4,'expected_version':0,'content_revision':'1','mutation_id':str(uuid.uuid4())},headers=self.headers)
        s=self.start('daily')
        row=self.rows('study_sessions')[0]
        queue=json.loads(row['queue_json'])
        self.assertEqual([q['source'] for q in queue[:5]],['practice','legacy','practice','legacy','practice'])

    def test_cumulative_failure_waits_until_next_daily_remediation(self):
        self.client.post('/api/v1/reviews',json={'item_id':'recall:test01','rating':4,'expected_version':0,'content_revision':'1','mutation_id':str(uuid.uuid4())},headers=self.headers)
        s=self.start();s=self.finish_current(s)
        cumulative=self.start('cumulative')
        count=cumulative['total']
        cumulative=self.finish_current(cumulative,answer='0')
        self.assertEqual(cumulative['total'],count)
        self.assertEqual(cumulative['status'],'completed')
        self.assertEqual(len(self.rows('remediation_targets')),1)
        daily=self.start('daily')
        queue=json.loads(next(x for x in self.rows('study_sessions') if x['id']==daily['session_id'])['queue_json'])
        target=next(x for x in queue if x.get('remediation'))
        self.assertEqual(target['id'],'practice:test0:worked')
        self.assertIsNone(self.rows('remediation_targets')[0]['resolved_at'])

    def test_missing_complexity_rationale_and_stale_rendered_blocks_fail_before_storage(self):
        path=self.root/'content/learning/paths.json';original=json.loads(path.read_text())
        missing=deepcopy(original);missing['activities'][0]['complexity_rationale']=' '
        path.write_text(json.dumps(missing))
        target=Path(self.temp.name)/'missing-rationale-data'
        with self.assertRaisesRegex(ValueError,'complexity rationale'):create_app(self.root,target,testing=True)
        self.assertFalse(target.exists())
        stale=deepcopy(original);stale['activities'][0]['front_blocks'][0]['text']='Changed content without recompilation';stale['activities'][0]['revision']='2'
        path.write_text(json.dumps(stale));target=Path(self.temp.name)/'stale-render-data'
        with self.assertRaisesRegex(ValueError,'Stale compiled practice'):create_app(self.root,target,testing=True)
        self.assertFalse(target.exists())

    def test_authored_td_hint_coverage_and_digest_validation(self):
        from hashlib import sha256
        questions=json.loads((self.root/'content/learning/questions.json').read_text())['questions']
        items=[{'question_id':q['id'],'hints':[{'level':i,'blocks':[{'type':'paragraph','source':'Hint '+str(i)}]} for i in (1,2,3)]} for q in questions]
        authored={'schema_version':1,'revision':'2.1.0','original_questions_sha256':sha256((self.root/'content/learning/questions.json').read_bytes()).hexdigest(),'items':items}
        path=self.root/'content/learning/hints.json';path.write_text(json.dumps(authored))
        target=Path(self.temp.name)/'incomplete-hints-data'
        with self.assertRaisesRegex(ValueError,'cover every active'):create_app(self.root,target,testing=True)
        self.assertFalse(target.exists())
        compiled={'items':{q['id']:['<p>Hint</p>']*3 for q in questions},'source_digests':{item['question_id']:[__import__('server.db',fromlist=['fingerprint']).fingerprint(h['blocks']) for h in item['hints']] for item in items}}
        out=self.root/'assets/learning/hints-fragments.json';out.write_text(json.dumps(compiled));self.reload()
        compiled['source_digests'][items[0]['question_id']][0]='0'*64;out.write_text(json.dumps(compiled))
        target=Path(self.temp.name)/'stale-hints-data'
        with self.assertRaisesRegex(ValueError,'Stale compiled TD hint'):create_app(self.root,target,testing=True)
        self.assertFalse(target.exists())
        out.unlink();target=Path(self.temp.name)/'missing-hints-data'
        with self.assertRaisesRegex(ValueError,'must be compiled'):create_app(self.root,target,testing=True)
        self.assertFalse(target.exists())

    def test_practice_metadata_change_preserves_due_state_and_history(self):
        s=self.reach(self.start(),'a');s=self.finish_current(s,answer='1/3')
        states=self.rows('practice_state');attempts=self.rows('practice_attempts')
        path=self.root/'content/learning/paths.json';doc=json.loads(path.read_text())
        item=next(x for x in doc['activities'] if x['id']=='practice:test0:a')
        item['complexity']=4;item['complexity_rationale']='Reviewed metadata adjustment.'
        path.write_text(json.dumps(doc));self.reload()
        self.assertEqual(self.rows('practice_state'),states)
        self.assertEqual(self.rows('practice_attempts'),attempts)
        with self.db.connection() as c:
            self.assertEqual(c.execute("SELECT needs_refresh FROM practice_catalog WHERE id='practice:test0:a'").fetchone()[0],0)

    def test_numeric_plus_proof_records_mixed_scope_and_requires_self_rating(self):
        path=self.root/'content/learning/paths.json';doc=json.loads(path.read_text())
        item=next(x for x in doc['activities'] if x['id']=='practice:test0:a')
        item.update(assessment_mode='objective-and-self',verification_scope='final-answer-only',revision='2')
        path.write_text(json.dumps(doc));self.reload()
        s=self.reach(self.start(),'a');s=self.act(s,'check',answer='1/3')
        self.assertEqual(s['current']['checked']['verification_scope'],'final-answer-only')
        # Check alone has not recorded an attempted proof.
        self.assertFalse(any(r['item_id']=='practice:test0:a' for r in self.rows('practice_attempts')))
        s=self.act(s,'answer',rating='orange')
        self.assertEqual(s['last_result']['assessment'],'mixed')
        self.assertEqual(s['last_result']['rating'],'orange')
        self.assertFalse(s['last_result']['qualified'])
        event=json.loads(next(r for r in self.rows('practice_attempts') if r['item_id']=='practice:test0:a')['data_json'])
        self.assertEqual(event['verification_scope'],'final-answer-only')
        self.assertEqual(event['self_assessment_rating'],'orange')
        self.assertTrue(event['checked']['correct'])

    def test_resync_after_original_item_changed_preserves_exposure_and_unblocks(self):
        s=self.start('daily');self.assertEqual(s['current']['source'],'legacy')
        original=s['current'];s=self.act(s,'reveal')
        response=self.client.post('/api/v1/reviews',json={'item_id':original['id'],'rating':4,'expected_version':original['item_version'],'content_revision':original['content_revision'],'mutation_id':str(uuid.uuid4())},headers=self.headers)
        self.assertEqual(response.status_code,200)
        conflict=self.act(s,'answer',409,rating=4)
        self.assertEqual(conflict['error']['code'],'stale_item')
        before=len(self.rows('review_attempts'))
        s=self.act(s,'resync')
        self.assertEqual(len(self.rows('review_attempts')),before)
        self.assertTrue(s['current']['revealed'])
        s=self.act(s,'answer',rating=4)
        self.assertTrue(s['last_result']['assisted'])
        self.assertEqual(s['last_result']['rating'],'red')
        self.assertEqual(len(self.rows('review_attempts')),before+1)

    def test_practice_resync_does_not_reuse_revealed_answer_as_independent_evidence(self):
        a=self.reach(self.start(),'a');b=self.start('diagnostic')
        b=self.act(b,'check',answer='1/3')
        a=self.finish_current(a,answer='1/3')
        result=self.act(b,'answer',409,rating='green')
        self.assertEqual(result['error']['code'],'stale_item')
        b=self.act(b,'resync')
        self.assertTrue(b['current']['checked']['assisted'])
        b=self.act(b,'answer',rating='green')
        self.assertEqual(b['last_result']['rating'],'orange')
        self.assertFalse(b['last_result']['qualified'])

    def test_failed_diagnostic_routes_unknown_prerequisite_before_advanced_example(self):
        s=self.start('diagnostic');s=self.finish_current(s,answer='0')
        self.assertEqual(len(self.rows('remediation_targets')),1)
        daily=self.start('daily')
        self.assertEqual(daily['current']['source'],'legacy')
        item=self.app.config['BACO_CONTENT']['items'][daily['current']['id']]
        self.assertEqual(item['category'],'recall')
        self.assertIn('knowledge:projection',item['knowledge_ids'])
        self.assertFalse(self.rows('remediation_targets')[0]['resolved_at'])

    def test_external_foundation_reference_is_seen_without_mastery_credit(self):
        path=self.root/'content/learning/catalog.json';catalog=json.loads(path.read_text())
        catalog['knowledge'].append({'id':'external:base','label':'Base extérieure','description':'Manipuler une base vectorielle.','external':True,'source_refs':[],'usage_refs':[{'page':'cours','anchor':'cours-t54'}],'revision':'1'})
        catalog['edges'].append({'source':'external:base','target':'knowledge:projection','type':'requires','rationale':'Fixture direct dependency'})
        path.write_text(json.dumps(catalog));self.reload()
        s=self.start('daily')
        self.assertEqual(s['current']['source'],'foundation')
        self.assertEqual(s['current']['kind'],'worked')
        before=self.rows('practice_attempts')
        s=self.finish_current(s)
        self.assertEqual(self.rows('practice_attempts'),before)
        overview=self.client.get('/api/v1/study/overview').get_json()
        self.assertEqual(overview['modules'][0]['external_prerequisites'],[])
        self.assertFalse(overview['modules'][0]['available'])


class MigrationTests(unittest.TestCase):
    def test_v1_upgrade_and_interruption_preserve_all_original_tables(self):
        with tempfile.TemporaryDirectory(prefix='baco-migration-test-') as folder:
            root=Path(folder)/'project';root.mkdir();fixture_content(root);fixture_paths(root)
            data=Path(folder)/'data';data.mkdir();path=data/'study.sqlite3'
            c=sqlite3.connect(path);c.executescript((root/'migrations/001_initial.sql').read_text())
            c.execute('PRAGMA user_version=1');c.execute('INSERT INTO settings VALUES (?,?)',('policy',canonical(DEFAULT_POLICY)));c.commit();c.close()
            db=Database(data,root);db.reconcile(load_content(root))
            db.mark('td4:e12:q4:c',{'status':'red','expected_version':0,'mutation_id':str(uuid.uuid4())})
            before=db.export()
            def fault(point):
                if point=='during_migration':raise sqlite3.OperationalError('interrupted upgrade')
            with self.assertRaises(sqlite3.OperationalError):create_app(root,data,testing=True,fault_hook=fault)
            self.assertEqual(db.export(),before)
            self.assertEqual(db.integrity()['schema_version'],1)
            app=create_app(root,data,testing=True);new=app.config['BACO_DB']
            after=new.export()
            self.assertEqual(after['schema_version'],2)
            for name in OLD_TABLES:self.assertEqual(after['tables'][name],before['tables'][name],name)
            self.assertGreaterEqual(len(list((data/'backups').glob('*before-schema-migration*'))),1)
            repeat=new.export();create_app(root,data,testing=True)
            self.assertEqual(new.export(),repeat)
            backup=new.backup();target=Path(folder)/'restored/study.sqlite3';restore_to_new(backup,target)
            self.assertEqual(Database(target.parent,root).export(),new.export())
