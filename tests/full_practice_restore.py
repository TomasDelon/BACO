#!/usr/bin/env python3
"""Restore the real compiled BACO bank with populated adaptive learning state.

All learner-like records below are synthetic and written through production API
handlers into TemporaryDirectory. No personal database is opened. The only
project output is the validation report. This is a persistence/API integration
gate, not a browser-rendering test or a replacement for the schema unit tests.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.app import create_app
from server.db import Database, restore_to_new


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bank_hashes(project):
    return {str(p.relative_to(project)): file_digest(p)
            for name in ('content', 'assets/learning', 'migrations')
            for p in sorted((project / name).rglob('*')) if p.is_file()}


def table_summary(export):
    return {name: {'rows': len(rows), 'sha256': digest(rows)}
            for name, rows in export['tables'].items()}


def api(app):
    client = app.test_client()
    boot = client.get('/api/v1/bootstrap')
    assert boot.status_code == 200, boot.get_json()
    return client, {'X-BACO-Token': boot.get_json()['mutation_token'], 'Origin': 'http://localhost'}


def get(client, path):
    response = client.get(path)
    assert response.status_code == 200, (path, response.status_code, response.get_json())
    return response.get_json()


def mutate(client, headers, path, payload, method='post'):
    response = getattr(client, method)(path, json=payload, headers=headers)
    assert response.status_code == 200, (path, response.status_code, response.get_json())
    return response.get_json()


def read_snapshot(client, sessions):
    return {
        'sessions': {sid: get(client, '/api/v1/study/sessions/' + sid) for sid in sessions},
        'overview': get(client, '/api/v1/study/overview'),
        'analytics': get(client, '/api/v1/study/analytics'),
        'card_history': get(client, '/api/v1/items/recall:cours-d1/history'),
        'exercise_history': get(client, '/api/v1/items/td4:e12:q4:c/history'),
    }


def restart_child(project, directory, at, sessions):
    """A different interpreter loads the actual compiled bank and restored DB."""
    child = r'''
import json,sys
from datetime import datetime
from server.app import create_app
app=create_app(sys.argv[1],sys.argv[2],clock=lambda:datetime.fromisoformat(sys.argv[3]),testing=True,fuzzing=False)
c=app.test_client()
def read(path):
    r=c.get(path)
    assert r.status_code==200,(path,r.status_code,r.get_json())
    return r.get_json()
ids=json.loads(sys.argv[4])
before=app.config['BACO_DB'].export()
snapshot={
    'sessions':{sid:read('/api/v1/study/sessions/'+sid) for sid in ids},
    'overview':read('/api/v1/study/overview'),
    'analytics':read('/api/v1/study/analytics'),
    'card_history':read('/api/v1/items/recall:cours-d1/history'),
    'exercise_history':read('/api/v1/items/td4:e12:q4:c/history'),
}
assert app.config['BACO_DB'].export()==before
print(json.dumps({'export':before,'snapshot':snapshot,'integrity':app.config['BACO_DB'].integrity()},ensure_ascii=False))
'''
    result = subprocess.run([sys.executable, '-c', child, str(project), str(directory),
                             at.isoformat(), json.dumps(sessions)],
                            env={**os.environ, 'PYTHONPATH': str(ROOT)},
                            cwd=project, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def run(project):
    original_hashes = bank_hashes(project)
    report = {'schema_version': 1, 'status': 'running',
              'test': 'full compiled-bank adaptive backup, restore and restart',
              'scope': 'Production Flask API handlers, real content loaders, real SQLite and FSRS, plus a fresh Python interpreter. No personal data or synthetic content/rendering fixtures.',
              'script_sha256': file_digest(Path(__file__).resolve()),
              'source_bank_sha256': original_hashes, 'stages': []}
    now = [datetime(2026, 11, 27, 14, tzinfo=timezone.utc)]
    sequence = [0]

    def payload(**data):
        sequence[0] += 1
        return {'mutation_id': str(uuid.uuid5(uuid.NAMESPACE_URL, 'baco-full-practice-restore:' + str(sequence[0]))), **data}

    try:
        with tempfile.TemporaryDirectory(prefix='baco-full-practice-restore-') as temporary:
            folder = Path(temporary).resolve()
            assert not folder.is_relative_to(project)
            first_data = folder / 'original-test-data'
            restored_data = folder / 'restored-test-data'
            app = create_app(project, first_data, clock=lambda: now[0], testing=True, fuzzing=False)
            client, headers = api(app)
            db = app.config['BACO_DB']
            study = app.config['BACO_STUDY']
            assert len(app.config['BACO_CONTENT']['items']) == 409
            assert len(study.activities) == 120
            assert len(study.modules) == 24
            assert len(study.practice['hints']) == 126
            assert not db.path.is_relative_to(project)

            def post(path, data):
                now[0] += timedelta(seconds=1)
                return mutate(client, headers, path, data)

            def act(session, action, **data):
                return post('/api/v1/study/sessions/' + session['session_id'] + '/' + action,
                            payload(expected_version=session['version'], **data))

            # Persist original card/exercise state alongside the new tables.
            card = get(client, '/api/v1/items/recall:cours-d1')
            post('/api/v1/reviews', payload(item_id=card['id'], rating=4, expected_version=card['version'],
                                          content_revision=card['content_revision'], note='Synthetic original recall note, restore gate.'))
            now[0] += timedelta(seconds=1)
            mark = mutate(client, headers, '/api/v1/exercises/td4:e12:q4:c/mark',
                          payload(status='orange', expected_version=0), method='put')
            exercise = get(client, '/api/v1/items/td4:e12:q4:c')
            assert mark['version'] == exercise['version']
            post('/api/v1/reviews', payload(item_id=exercise['id'], rating='green', expected_version=exercise['version'],
                                          content_revision=exercise['content_revision'], note='Synthetic original TD note, restore gate.'))

            # A failed independent norm task creates a real pending remediation.
            norms = post('/api/v1/study/sessions', payload(mode='practice', module_id='module:norms'))
            assert norms['current']['id'] == 'practice:norms:worked'
            norms = act(norms, 'reveal')
            norms = act(norms, 'answer', rating='viewed', note='Synthetic private example note: méthode du cours.')
            assert norms['current']['id'] == 'practice:norms:guided'
            norms = act(norms, 'hint')
            norms = act(norms, 'reveal')
            norms = act(norms, 'answer', rating='orange', note='Synthetic private guided note: vérifier le cas nul.')
            assert norms['current']['id'] == 'practice:norms:independent-1'
            norms = act(norms, 'check', answer=['0', '0'])
            assert norms['current']['checked']['correct'] is False
            failed_note = 'Synthetic PRIVATE attempt: confondu somme et maximum. <b>À reprendre</b>.'
            norms = act(norms, 'answer', rating='red', note=failed_note, feedback_code='calculation')
            assert norms['current']['id'] == 'practice:norms:worked'
            assert norms['index'] == 3 and norms['total'] == 6
            # Keep this suggested example unfinished so the target stays pending.
            assert norms['status'] == 'active' and not norms['current']['revealed']

            # A second active session persists cursor + hint + checked reveal.
            diff = post('/api/v1/study/sessions', payload(mode='practice', module_id='module:differentiate'))
            diff = act(diff, 'reveal')
            diff = act(diff, 'answer', rating='viewed', note='Synthetic private differential example note.')
            assert diff['current']['id'] == 'practice:differentiate:guided'
            diff = act(diff, 'hint')
            diff = act(diff, 'check', answer=['4', '2'])
            assert diff['index'] == 1 and diff['current']['hint_count'] == 1
            assert diff['current']['revealed'] and diff['current']['checked']['correct']
            assert len(diff['current']['hint_html']) == 1 and diff['current']['back_html'].strip()

            feedback_note = 'Synthetic PRIVATE feedback: é/λ and <script>literal text</script>; preserve exactly.'
            feedback_payload = payload(item_id='practice:norms:independent-1', kind='unclear', note=feedback_note)
            feedback_result = post('/api/v1/study/feedback', feedback_payload)
            sessions = [norms['session_id'], diff['session_id']]
            seeded = db.export()
            assert len(seeded['tables']) == 17
            new_tables = ('practice_catalog', 'practice_state', 'practice_attempts', 'study_sessions',
                          'study_events', 'content_feedback', 'adaptive_meta', 'remediation_targets')
            assert all(seeded['tables'][name] for name in new_tables), 'Every adaptive table must contain real API-generated records'
            assert len(seeded['tables']['catalog_items']) == 409
            assert len(seeded['tables']['practice_catalog']) == 120
            assert len(seeded['tables']['practice_attempts']) == 4
            assert len(seeded['tables']['study_sessions']) == 2
            assert all(row['status'] == 'active' for row in seeded['tables']['study_sessions'])
            assert len(seeded['tables']['remediation_targets']) == 1
            target = seeded['tables']['remediation_targets'][0]
            assert target['module_id'] == 'module:norms' and target['resolved_at'] is None
            assert target['source_item_id'] == 'practice:norms:independent-1'
            assert any(json.loads(row['data_json']).get('note') == failed_note for row in seeded['tables']['practice_attempts'])
            assert seeded['tables']['content_feedback'][0]['note'] == feedback_note
            exposures = [row for row in seeded['tables']['adaptive_meta'] if row['key'].startswith('study_exposure:')]
            assert exposures and any('practice:differentiate:guided' in row['key'] for row in exposures)
            raw_session = next(row for row in seeded['tables']['study_sessions'] if row['id'] == diff['session_id'])
            step = json.loads(raw_session['step_json'])
            assert raw_session['cursor'] == 1 and step['hint_count'] == 1 and step['revealed']
            assert step['checked'] == {'answer': ['4', '2'], 'correct': True}
            before_behavior = read_snapshot(client, sessions)
            assert db.export() == seeded, 'Read APIs must not mutate the saved session or history'
            report['stages'].append({'name': 'populate_real_bank_through_apis', 'status': 'pass',
                                      'tables': table_summary(seeded), 'populated_adaptive_tables': list(new_tables),
                                      'active_session_ids': sessions, 'paused_cursor': 1, 'paused_hint_count': 1,
                                      'pending_remediation_targets': 1, 'exposure_records': len(exposures),
                                      'private_attempt_note_exact': True, 'private_feedback_exact': True})

            backup = db.backup(reason='full-practice-restore')
            assert backup.is_relative_to(folder)
            target_path = restored_data / 'study.sqlite3'
            restore_to_new(backup, target_path)
            restored_raw = Database(restored_data, project, clock=lambda: now[0])
            assert restored_raw.export() == seeded, 'Backup/restore must preserve all 17 exported tables exactly'
            assert restored_raw.integrity() == {'integrity_check': 'ok', 'foreign_key_errors': [], 'schema_version': 2}
            try:
                restore_to_new(backup, target_path)
            except ValueError:
                pass
            else:
                raise AssertionError('Restore overwrote an existing destination')
            report['stages'].append({'name': 'backup_restore_all_17_tables', 'status': 'pass',
                                      'all_tables_exact': True, 'table_names': list(seeded['tables']),
                                      'overwrite_refused': True, 'integrity': restored_raw.integrity()})

            restarted = restart_child(project, restored_data, now[0], sessions)
            assert restarted['export'] == seeded, 'Fresh process startup changed restored data'
            assert restarted['snapshot'] == before_behavior, 'Active session/read behavior changed after restart'
            assert restarted['integrity']['integrity_check'] == 'ok'
            report['stages'].append({'name': 'fresh_interpreter_app_restart', 'status': 'pass',
                                      'all_tables_exact': True, 'all_read_api_responses_exact': True,
                                      'behavior_sha256': digest(before_behavior), 'integrity': restarted['integrity']})

            restored_app = create_app(project, restored_data, clock=lambda: now[0], testing=True, fuzzing=False)
            restored_client, restored_headers = api(restored_app)
            restored_db = restored_app.config['BACO_DB']
            assert restored_db.export() == seeded
            # A recorded mutation remains a no-op after restoring into a new DB.
            assert mutate(restored_client, restored_headers, '/api/v1/study/feedback', feedback_payload) == feedback_result
            assert restored_db.export() == seeded

            # The same pending answer must advance the two independent DBs
            # identically, preserving assistance and recording the same note.
            now[0] += timedelta(seconds=1)
            continue_note = 'Synthetic PRIVATE resumed answer note: exact after restore.'
            continuation = payload(expected_version=diff['version'], rating='green', note=continue_note,
                                   feedback_code='guided-check')
            endpoint = '/api/v1/study/sessions/' + diff['session_id'] + '/answer'
            first_response = mutate(client, headers, endpoint, continuation)
            restored_response = mutate(restored_client, restored_headers, endpoint, continuation)
            assert restored_response == first_response
            assert first_response['index'] == 2
            assert first_response['current']['id'] == 'practice:differentiate:independent-1'
            assert not first_response['current']['revealed'] and first_response['current']['hint_count'] == 0
            assert first_response['last_result']['rating'] == 'orange'
            assert first_response['last_result']['assisted'] and not first_response['last_result']['qualified']
            final = db.export()
            assert restored_db.export() == final, 'Continuation diverged between original and restored tables'
            assert len(final['tables']['practice_attempts']) == 5
            last_attempt = json.loads(final['tables']['practice_attempts'][-1]['data_json'])
            assert last_attempt['note'] == continue_note and last_attempt['hint_count'] == 1
            assert any(row['resolved_at'] is None for row in final['tables']['remediation_targets'])
            assert mutate(restored_client, restored_headers, endpoint, continuation) == restored_response
            assert restored_db.export() == final, 'Replaying the resumed answer duplicated or changed data'
            assert db.export() == final, 'Mutating restored DB unexpectedly changed original DB'
            report['stages'].append({'name': 'same_pending_answer_and_exactly_once_replay', 'status': 'pass',
                                      'responses_exact': True, 'all_tables_exact': True, 'cursor_after': 2,
                                      'assistance_preserved': True, 'guided_success_did_not_gain_mastery': True,
                                      'feedback_replay_no_write': True, 'answer_replay_no_write': True,
                                      'private_resumed_note_exact': True, 'tables': table_summary(final)})
            report['final_counts'] = {name: len(rows) for name, rows in final['tables'].items()}
            report['temporary_databases_outside_project'] = True
            report['actual_bank'] = {'original_items': 409, 'activities': 120, 'modules': 24, 'hint_packs': 126,
                                     'content_fingerprint': app.config['BACO_CONTENT']['fingerprint'],
                                     'practice_fingerprint': study.practice['fingerprint']}
        report['temporary_data_removed'] = not folder.exists()
        assert report['temporary_data_removed']
        report['source_bank_unchanged'] = bank_hashes(project) == original_hashes
        assert report['source_bank_unchanged']
        report['status'] = 'pass'
        return report
    finally:
        assert bank_hashes(project) == original_hashes, 'The real source or compiled bank changed during this restore test'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT)
    parser.add_argument('--report', type=Path, default=ROOT / 'quality/v2.1/full-practice-restore.json')
    args = parser.parse_args()
    try:
        report = run(args.project.resolve())
    except Exception as error:
        report = {'schema_version': 1, 'status': 'fail', 'error': str(error), 'traceback': traceback.format_exc()}
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
        raise
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': report['status'], 'stages': len(report['stages']), 'actual_bank': report['actual_bank'],
                      'final_counts': report['final_counts'], 'source_bank_unchanged': report['source_bank_unchanged'],
                      'temporary_data_removed': report['temporary_data_removed'], 'report': str(args.report)},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
