#!/usr/bin/env python3
"""Audit local reference closure and equality of the packaged personal skill."""
import hashlib,json,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PERSONAL=Path('/home/agent/.codex/skills/remote-skills/skill-6b08c467483881919e5733670ec97362')
PACKAGED=ROOT/'skills/baco-learning-content'
checks=[]
for skill in [PERSONAL,PACKAGED]:
 for doc in sorted(skill.rglob('*.md')):
  text=doc.read_text();targets=[]
  for match in re.finditer(r'\[[^\]]+\]\(([^)]+)\)',text):
   value=match.group(1).split('#',1)[0]
   if value and not re.match(r'^[a-z]+:',value):targets.append((value,'relative-markdown-link'))
  for value in re.findall(r'`([^`\n]+)`',text):
   if value.endswith('.md'):targets.append((value,'document-reference'))
   if value=='Cours/lectures_temp.pdf':
    official=ROOT.parent/'baco-v2-official'/"[26-27] Bases d'analyse convexe et optimisation"/value
    assert official.is_file(),official
    checks.append({'copy':skill.name,'document':str(doc.relative_to(skill)),'reference':value,'kind':'external-course-source-citation','resolved':True})
  for value,kind in sorted(set(targets)):
   path=(skill/value) if value.startswith('references/') else (doc.parent/value)
   assert path.is_file(),(doc,value)
   checks.append({'copy':skill.name,'document':str(doc.relative_to(skill)),'reference':value,'kind':kind,'resolved':True})
 metadata=skill/'agents/openai.yaml'
 for value in re.findall(r'(?m)^\s+icon_(?:small|large):\s+(\S+)\s*$',metadata.read_text()):
  assert (skill/value).is_file(),value
  checks.append({'copy':skill.name,'document':'agents/openai.yaml','reference':value,'kind':'interface-asset','resolved':True})
files=[]
for p in sorted(PERSONAL.rglob('*')):
 if p.is_file():
  rel=p.relative_to(PERSONAL);assert p.read_bytes()==(PACKAGED/rel).read_bytes()
  files.append({'path':str(rel),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
assert {str(p.relative_to(PACKAGED)) for p in PACKAGED.rglob('*') if p.is_file()}=={x['path'] for x in files}
commit=subprocess.check_output(['git','rev-parse','origin/master'],cwd=PERSONAL.parent,text=True).strip()
report={'status':'passed','scope':'All Markdown relative links, Markdown filename references and interface icon assets in both skill copies; the explicit course PDF citation is checked against its actual project source rather than mislabeled as a bundled skill dependency.','commit':commit,'all_files_match':True,'files':files,'checks':checks}
(ROOT/'quality/skill-reference-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','files':len(files),'resolved_checks':len(checks),'commit':commit},indent=2))
