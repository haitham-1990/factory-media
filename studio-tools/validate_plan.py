"""Validate an editorial production plan against an exported studio-v2 catalog.
This gate checks structure and explicit human signoffs, not truth or legal advice.
Usage: python validate_plan.py plan.json catalog.json [--publication]
"""
import json,sys,pathlib,argparse
from urllib.parse import urlparse
CATEGORIES={"scene":"scenes","camera":"cameras","type":"typography","transition":"transitions","texture":"textures"}
def load(path):return json.loads(pathlib.Path(path).read_text())
def validate(plan,catalog,publication=False):
    errors=[];warn=[]
    def require(ok,msg):
        if not ok:errors.append(msg)
    require(plan.get("language")=="ar","language must be ar")
    require(plan.get("fps")==30,"fps must be 30")
    require(plan.get("size")==[1080,1920] or plan.get("size")==[1920,1080],"size must be Full HD portrait or landscape")
    require(plan.get("publication_mode")=="manual-review","automatic publication prohibited")
    require(plan.get("work_authorized") is False,"Work disabled by default")
    require(plan.get("elevenlabs_authorized") is False,"ElevenLabs disabled by default")
    assets={a.get("id"):a for a in plan.get("assets",[])}
    claims={a.get("id"):a for a in plan.get("claims",[])}
    require(None not in assets and len(assets)==len(plan.get("assets",[])),"invalid/duplicate asset IDs")
    require(None not in claims and len(claims)==len(plan.get("claims",[])),"invalid/duplicate claim IDs")
    def https(s):
        return isinstance(s,str) and urlparse(s).scheme=="https" and bool(urlparse(s).hostname)
    for aid,a in assets.items():
        for field in ("title","creator","source","license","credit","modifications"):
            require(bool(a.get(field)),f"{aid}: missing {field}")
        require(https(a.get("source")),f"{aid}: source must be HTTPS")
        if publication:
            require(a.get("rights_review")=="approved" and a.get("commercial_use") is True and a.get("adaptation_allowed") is True,f"{aid}: rights not cleared")
        elif a.get("rights_review")!="approved":warn.append(f"{aid}: rights pending")
    for cid,c in claims.items():
        require(bool(c.get("text")),f"{cid}: no claim text")
        refs=c.get("sources",[])
        require(bool(refs) and all(https(s) for s in refs),f"{cid}: cite primary evidence")
        if c.get("disputed"):require(len(set(refs))>=2,f"{cid}: needs independent corroboration")
        if publication:require(c.get("fact_review")=="approved",f"{cid}: fact review pending")
    duration=0
    shots=plan.get("shots",[])
    require(bool(shots),"no shots")
    for i,s in enumerate(shots):
        label=f"shot {i+1}"
        n=s.get("frames",0)
        require(isinstance(n,int) and 1<=n<=450,f"{label}: invalid duration")
        duration+=n if isinstance(n,int) else 0
        for key,cat in CATEGORIES.items():
            require(s.get(key) in {x["id"] for x in catalog[cat]},f"{label}: unknown {key}")
        require(bool(s.get("narrative_purpose")),f"{label}: no narrative purpose")
        require(bool(s.get("visual_action")),f"{label}: no visual action")
        for a in s.get("assets",[]):require(a in assets,f"{label}: unknown asset {a}")
        for c in s.get("claims",[]):require(c in claims,f"{label}: unknown claim {c}")
        if s.get("is_composite"):require(bool(s.get("illustration_label")),f"{label}: composite must be labeled")
        if s.get("scene","").startswith("map-"):
            require(bool(s.get("geo_source")) or bool(s.get("illustration_label")),f"{label}: map provenance or schematic label required")
        if s.get("scene","").startswith("data-"):require(bool(s.get("claims")),f"{label}: data requires evidence")
    require(15<=duration/30<=120,"draft duration outside 15–120 seconds")
    if publication:
        for key in ["editorial","visual","audio","rights","facts","account"]:
            require(plan.get("approval",{}).get(key)=="approved",f"approval missing: {key}")
    return {"status":"PASS" if not errors else "FAIL","duration_seconds":duration/30,"errors":errors,"warnings":warn,"publication_check":publication}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("plan");p.add_argument("catalog");p.add_argument("--publication",action="store_true")
    a=p.parse_args();r=validate(load(a.plan),load(a.catalog),a.publication);print(json.dumps(r,ensure_ascii=False,indent=2));sys.exit(bool(r["errors"]))
