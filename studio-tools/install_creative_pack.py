"""Fetch scoped reference snapshots; never run upstream installers or copy reference media."""
import concurrent.futures,hashlib,json,pathlib,urllib.request,urllib.parse
OUT=pathlib.Path("creative-pack");OUT.mkdir(exist_ok=True)
SOURCES={
"Vincentwei1021/video-shotcraft":("shot composition, shot recipes",("shot","recipe","reference","skill")),
"bangtutorial/bang-motion":("continuous action and motion",("skill","reference","principle","style","guide")),
"google-labs-code/design.md":("design system",("spec","schema","skill","docs")),
"OpenMontageInc/OpenMontage":("montage pipeline; AGPL isolated reference",("skill","pipeline","guide")),
"emilkowalski/skills":("easing and animation review",("skill","animate","review","reference")),
"iart-ai/map-animation-skills":("geographic motion",("skill","reference")),
"google-gemini/demolab":("creative frontend direction; no Gemini API",("gemini-frontend-design",)),
"Tonejs/Tone.js":("original audio synthesis",("docs","guide")),
"DavidHDev/react-bits":("restricted-license inspiration only",()),
"ChromeDevTools/chrome-devtools-mcp":("isolated browser QA",("skill","tool-reference","docs")),
"GoogleChrome/modern-web-guidance":("modern motion and rendering",("skill","animation","transition","guide"))}
def get(url,limit=12_000_000):
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"VOX-Studio-reference-audit/1.0","Accept":"application/vnd.github+json" if "api.github.com" in url else "*/*"}),timeout=25) as r:
        b=r.read(limit+1)
        if len(b)>limit:raise ValueError("size limit")
        return b
def api(path):return json.loads(get("https://api.github.com/"+path))
def collect(item):
    repo,(purpose,patterns)=item; rec={"repo":repo,"purpose":purpose,"status":"blocked"}
    try:
        meta=api("repos/"+repo)
        sha=api("repos/"+repo+"/commits/"+meta["default_branch"])["sha"]
        t=api("repos/"+repo+"/git/trees/"+sha+"?recursive=1")
        if t.get("truncated"):raise ValueError("truncated tree")
        files=[x for x in t["tree"] if x["type"]=="blob" and x.get("mode")=="100644" and x.get("size",0)<220000]
        lic=next((x["path"] for x in files if x["path"].lower() in ("license","license.md","license.txt","copying")),None)
        base="https://raw.githubusercontent.com/"+repo+"/"+sha+"/"
        raw=lambda name:get(base+urllib.parse.quote(name,safe="/"))
        text=raw(lic).decode("utf-8",errors="replace") if lic else ""
        spdx=(meta.get("license") or {}).get("spdx_id","UNKNOWN")
        rec.update(revision=sha,license=spdx,license_path=lic,source="https://github.com/"+repo+"/tree/"+sha)
        # Only permissive plain text references; no third-party code, media, model weights or API keys.
        safe=(("Permission is hereby granted" in text and "Commons Clause" not in text) or ("Apache License" in text and "Version 2.0" in text)) and spdx in ("MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause")
        if repo in ("OpenMontageInc/OpenMontage","DavidHDev/react-bits") or not safe:
            rec.update(status="reference-link-only",reason="restricted, copyleft or unverified terms; no code copied")
            return rec
        selected=[x["path"] for x in files if x["path"].lower().endswith(".md") and (x["path"].lower() in ("readme.md","skill.md","notice.md") or any(s in x["path"].lower() for s in patterns))]
        selected.sort(key=lambda x:(not x.lower().endswith("skill.md"),x.count("/"),x))
        selected=list(dict.fromkeys([lic]+selected[:45]+[x["path"] for x in files if x["path"].lower() in ("notice","notice.txt","notice.md")]))
        dest=OUT/"references"/repo.replace("/","__")
        hashes={}
        for path in selected:
            q=pathlib.PurePosixPath(path)
            if q.is_absolute() or ".." in q.parts:continue
            b=raw(path);target=dest/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b);hashes[path]=hashlib.sha256(b).hexdigest()
        rec.update(status="passive-reference-installed",files=len(hashes),skill_count=sum(p.lower().endswith("skill.md") for p in hashes),sha256=hashes,scope="selected text only; individual nested licenses and assets require review")
    except Exception as e:rec["error"]=str(e)
    return rec
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex: records=list(ex.map(collect,SOURCES.items()))
(OUT/"manifest.json").write_text(json.dumps(records,indent=2))
for r in records:print("CREATIVE_PACK",r["repo"],r["status"],r.get("license"),r.get("files",0),r.get("error",""),flush=True)
if any(r["status"]=="blocked" for r in records):raise SystemExit(1)
