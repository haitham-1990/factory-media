import json, os, pathlib, subprocess, concurrent.futures, urllib.request, urllib.parse, tarfile, io, re
ROOT=pathlib.Path("studio-output")
ROOT.mkdir(exist_ok=True)
REPOS=[
"imMamdouhaboammar/motion-graphics-skills",
"calesthio/OpenMontage",
"VisualxIntelligence/motion-tools-and-skills",
"iart-ai/motion-skills",
"heygen-com/hyperframes",
"remotion-dev/skills",
"iart-ai/map-animation-skills",
"iart-ai/data-animation-skills",
"iart-ai/explainer-video-skills",
"iart-ai/kinetic-typography-skills",
"manuvegax/motionsmith",
"resemble-ai/chatterbox"]
def fetch(url,limit=35_000_000):
    req=urllib.request.Request(url,headers={"User-Agent":"Arabic-Documentary-Studio/1.0","Accept":"*/*"})
    with urllib.request.urlopen(req,timeout=25) as r:
        raw=r.read(limit+1)
        if len(raw)>limit: raise ValueError("size limit")
        return raw
def api(path): return json.loads(fetch("https://api.github.com/"+path,2_000_000))
def inspect(repo):
    report={"repository":repo,"url":"https://github.com/"+repo,"status":"unavailable"}
    try:
        meta=api("repos/"+repo)
        sha=api("repos/"+repo+"/commits/"+meta["default_branch"])["sha"]
        license=(meta.get("license") or {}).get("spdx_id","UNKNOWN")
        report.update(commit=sha,license=license,description=meta.get("description"))
        if license in ("UNKNOWN","NOASSERTION"):
            report["status"]="license-review-required"
            return report
        raw=fetch("https://codeload.github.com/"+repo+"/tar.gz/"+sha)
        dest=ROOT/"skills"/repo.replace("/","__")
        dest.mkdir(parents=True,exist_ok=True)
        count=0
        with tarfile.open(fileobj=io.BytesIO(raw),mode="r:gz") as tar:
            for m in tar:
                name=m.name.split("/",1)[-1]
                parts=pathlib.PurePosixPath(name).parts
                if not m.isfile() or ".." in parts or m.size>350000 or count>=220: continue
                basename=pathlib.PurePosixPath(name).name.lower()
                is_doc=basename in ("skill.md","readme.md","license","license.md","license.txt","copying","notice","agents.md")
                is_ref=basename.endswith(".md") and any(p.lower() in ("skills","references","skill","rules","guides") for p in parts)
                if not (is_doc or is_ref): continue
                target=dest.joinpath(*parts)
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(tar.extractfile(m).read())
                count+=1
        report.update(status="reference-snapshot",documents=count)
    except Exception as e:
        report["error"]=str(e)
    return report
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: reports=list(pool.map(inspect,REPOS))
(ROOT/"skill-manifest.json").write_text(json.dumps(reports,indent=2,ensure_ascii=False))
for r in reports: print("SKILL",r["repository"],r["status"],r.get("license",""),r.get("documents",0),r.get("error",""))
