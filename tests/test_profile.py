import json,pathlib,re,hashlib
R=pathlib.Path(__file__).parent.parent
def canon(o): return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(",",":"))
def test_skills():
 for d in ["storyforge-router","storyforge-cef","storyforge-promise","storyforge-evalops"]:
  t=(R/"skills"/d/"SKILL.md").read_text()
  assert t.startswith("---"),d
  fm=t.split("---")[1]
  name=re.search(r"name:\s*(\S+)",fm).group(1); assert name==d and len(name)<=64
  desc=re.search(r"description:\s*(.+)",fm).group(1); assert 20<len(desc)<=1024,d
  assert len(t.splitlines())<500,d
def test_plugin():
 for p in ["plugin.json",".claude-plugin/plugin.json"]:
  j=json.loads((R/p).read_text()); assert j["name"] and j["version"]
  for sk in j.get("skills",[]): assert (R/sk).exists(),sk
def test_stack_lock():
 j=json.loads((R/"stack/stack.lock.json").read_text())
 assert len(j["wheels"])>=6
 for w in j["wheels"]: assert w["name"] and w["license"] and w["domain"] and w["integration"]
def test_schema():
 j=json.loads((R/"templates/story-state.schema.json").read_text()); assert j["type"]=="object"
 json.loads((R/"templates/truth-tracking.example.json").read_text())
def test_bundle():
 b=json.loads((R/"ambp/bundle.json").read_text())
 assert b["schema_version"]==1 and isinstance(b["revision"],str) and b["scope_state"] in ("OPEN","HOLD")
 for e in b["files"]:
  assert e["role"] and e["sha256"]==hashlib.sha256((R/"ambp"/e["path"]).read_bytes()).hexdigest(),e
 no={k:v for k,v in b.items() if k!="bundle_digest"}
 assert b["bundle_digest"]==hashlib.sha256(canon(no).encode()).hexdigest()
def test_dag():
 lines=(R/"ambp/dag.tsv").read_text().strip().splitlines()
 tasks={}
 for ln in lines[1:]:
  c=ln.split("\t"); tasks[c[0]]=[d for d in c[1].split(",") if d] if len(c)>1 else []
 assert all(d in tasks for ds in tasks.values() for d in ds)
def test_no_secrets():
 for p in R.rglob("*"):
  if p.is_file() and ".git" not in p.parts:
   t=p.read_text(errors="ignore")
   assert not re.search(r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",t),str(p)
