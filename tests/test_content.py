"""Negative fixtures test real release content invariants, not copied logic."""
import copy
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('validate_learning',ROOT/'scripts/validate_learning.py')
validator=importlib.util.module_from_spec(spec);spec.loader.exec_module(validator)

class ContentTests(unittest.TestCase):
 def setUp(self):
  self.folder=tempfile.TemporaryDirectory(prefix='baco-content-test-');self.root=Path(self.folder.name)
  shutil.copytree(ROOT/'content',self.root/'content')
 def tearDown(self):self.folder.cleanup()
 def change(self,file,mutator):
  path=self.root/'content/learning'/file;data=json.loads(path.read_text());mutator(data);path.write_text(json.dumps(data,ensure_ascii=False))
 def fails(self,pattern):
  with self.assertRaisesRegex(validator.ValidationError,pattern):validator.validate(self.root)
 def test_full_source_and_coverage(self):
  report=validator.validate(self.root);self.assertEqual(report['exercises'],52);self.assertEqual(report['callouts'],345)
 def test_missing_complexity_is_rejected(self):
  self.change('cards.json',lambda d:d['cards'][0].pop('complexity'));self.fails('complexity')
 def test_unreviewed_complexity_is_rejected(self):
  self.change('cards.json',lambda d:d['cards'][0].update(complexity_reviewed=False));self.fails('Complexity not reviewed')
 def test_unresolved_prerequisite_is_rejected(self):
  self.change('questions.json',lambda d:d['questions'][0]['prerequisites'].append('cours:missing'));self.fails('Unresolved')
 def test_cycle_is_rejected(self):
  def modify(d):
   edge=next(e for e in d['edges'] if e['type']=='requires');d['edges'].append({'source':edge.get('target',edge.get('to')),'target':edge.get('source',edge.get('from')),'type':'requires','rationale':'Injected fixture'})
  self.change('catalog.json',modify);self.fails('cycle')
 def test_wrong_correction_source_hash_is_rejected(self):
  self.change('questions.json',lambda d:d['questions'][0]['correction_spans'][0].update(sha256='0'*64));self.fails('Stale source span')
 def test_undocumented_answer_edit_is_rejected(self):
  def modify(d):
   card=next(c for c in d['cards'] if c['category']=='understanding');field='answer_blocks' if 'answer_blocks' in card else 'back_blocks';card[field].append({'type':'paragraph','source':'Une réponse différente sans nouvelle révision.'})
  self.change('cards.json',modify);self.fails('Unversioned semantic edit')
 def test_missing_callout_mapping_is_rejected(self):
  self.change('catalog.json',lambda d:d['callout_map'].pop());self.fails('Callout coverage mismatch')
 def test_duplicate_leaf_is_rejected(self):
  def modify(d):d['questions'][1]['leaf_ids']+=d['questions'][0]['leaf_ids']
  self.change('questions.json',modify);self.fails('Leaf assessed in multiple')
 def test_metadata_only_edit_and_reorder_keep_identity(self):
  original=json.loads((self.root/'content/learning/id-registry.json').read_text())['items']
  def modify(d):
   d['cards'].reverse();d['cards'][0]['label']='Titre révisé';d['cards'][0]['complexity']=2;d['cards'][0]['complexity_rationale']='Métadonnée corrigée après contrôle du nombre d’inférences.'
  self.change('cards.json',modify);validator.validate(self.root)
  self.assertEqual(original,json.loads((self.root/'content/learning/id-registry.json').read_text())['items'])
 def test_out_of_range_nested_slice_is_rejected(self):
  def modify(d):
   q=next(q for q in d['questions'] if q['id']=='td4:e12:q4:c');q['statement_spans'][0]['source_slice']=[0,99999]
  self.change('questions.json',modify);self.fails('Out-of-range')

if __name__=='__main__':unittest.main(verbosity=2)
