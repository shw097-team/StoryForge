#!/usr/bin/env python3
"""Deterministic verifier: structure/dialogue/wordcount checks for StoryForge outputs."""
import re,sys,json,pathlib
def check(path,spec):
    t=pathlib.Path(path).read_text(encoding="utf-8");r={}
    r["chars"]=len(t)
    if "min_chars" in spec: r["min_chars_pass"]=len(t)>=spec["min_chars"]
    if "required" in spec: r["required_missing"]=[s for s in spec["required"] if s not in t]
    if "forbidden" in spec: r["forbidden_present"]=[s for s in spec["forbidden"] if s in t]
    if "max_dialogue_lines" in spec:
        speakers=spec.get("dialogue_speakers",[])
        lines=[l for l in t.splitlines() if any(l.startswith(sp+"：") or l.startswith(sp+":") for sp in speakers)]
        r["dialogue_lines"]=len(lines);r["dialogue_pass"]=len(lines)<=spec["max_dialogue_lines"]
    r["pass"]=all(v for k,v in r.items() if k.endswith("_pass")) and not r.get("required_missing") and not r.get("forbidden_present")
    return r
if __name__=="__main__":
    spec=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
    assert spec, "spec required"
    r=check(sys.argv[1],spec);print(json.dumps(r,ensure_ascii=False,indent=1));sys.exit(0 if r["pass"] else 1)
    
