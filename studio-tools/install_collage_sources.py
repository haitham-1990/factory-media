"""Install pinned upstream skill/reference bundles without executing upstream scripts."""
import concurrent.futures, json, pathlib, urllib.request, re, hashlib, os
ROOT=pathlib.Path("collage-install-output");ROOT.mkdir(exist_ok=True)
SOURCES={
"SousekiL/vox-style-video":("MIT",["skill/","style/collage-motion/","references/notes/","src/collage/","scripts/"]),
"galokme/MixMatter":("MIT",["skills/mixmatter/"]),
"prakhar2603/collage-skill":("MIT",["kit/","tools/"]),
"polgarp/collage-design":("Apache-2.0",["references/","scripts/"]),
"x3allamerican/design-skills":("Apache-2.0",["skills/"]),
"danielgatis/rembg":("MIT",[]),
"pymatting/pymatting":("MIT",[])}
def get(url,limit=1_200_000):
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"VOX-Studio-collage-audit/1.0"}),timeout=22) as r:
        b=r.read(limit+1)
        if len(b)>limit:raise ValueError("file exceeds limit")
        return b
def api(path):return json.loads(get("https://api.github.com/"+path,6_000_000))
def install(pair):
    repo,(expected,folders)=pair
    dest=ROOT/"installed"/repo.replace("/","__")
    report={"repository":repo,"expected_license":expected,"status":"blocked"}
    try:
        meta=api("repos/"+repo);sha=api("repos/"+repo+"/commits/"+meta["default_branch"])["sha"]
        tree=api("repos/"+repo+"/git/trees/"+sha+"?recursive=1")
        report["commit"]=sha
        if tree.get("truncated"):raise ValueError("tree truncated")
        entries=[x for x in tree["tree"] if x["type"]=="blob" and x.get("mode")=="100644" and x.get("size",0)<650000]
        rootlic=next((x["path"] for x in entries if "/" not in x["path"] and x["path"].lower() in ["license","license.md","license.txt","copying"]),None)
        if not rootlic:raise ValueError("No root license")
        base="https://raw.githubusercontent.com/"+repo+"/"+sha+"/"
        lic=get(base+rootlic).decode("utf-8")
        if expected=="MIT" and not ("Permission is hereby granted" in lic and "without restriction" in lic):raise ValueError("MIT text mismatch")
        if expected=="Apache-2.0" and not ("Apache License" in lic and "Version 2.0" in lic):raise ValueError("Apache text mismatch")
        report.update(license=expected,license_file=rootlic)
        allowed_ext={".md",".txt",".json",".ts",".tsx",".mjs",".js",".css",".py",".sh",".swift",".toml",".yaml",".yml"}
        rootnames={"readme.md","skill.md","notice.md","notice","license","license.md","license.txt","package.json","package-lock.json","pyproject.toml","skills.json","terms.md","privacy.md","requirements.txt"}
        selected=[]
        for x in entries:
            name=x["path"];p=pathlib.PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts:continue
            if (len(p.parts)==1 and p.name.lower() in rootnames) or (any(name.startswith(f) for f in folders) and p.suffix.lower() in allowed_ext):
                selected.append(name)
        if rootlic not in selected:selected.append(rootlic)
        if len(selected)>650:raise ValueError("file count exceeds bound")
        hashes={}
        def download(path):
            b=get(base+urllib.parse.quote(path,safe="/"))
            target=dest/path
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(b)
            return path,hashlib.sha256(b).hexdigest()
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            hashes=dict(pool.map(download,selected))
        skills=[p for p in hashes if pathlib.PurePosixPath(p).name.lower()=="skill.md"]
        # executable source is archived in quarantine; only skill texts and references are installed as passive material.
        report.update(status="installed-reference-bundle",files=len(hashes),skill_count=len(skills),skill_paths=skills,sha256=hashes,execution="No upstream skill scripts executed; source reviewed before any future run; reference media and model weights excluded.")
    except Exception as e:report["error"]=str(e)
    print("INSTALL",repo,report["status"],report.get("license"),report.get("files",0),report.get("skill_count",0),report.get("error",""),flush=True)
    return report
if __name__=="__main__":
    import urllib.parse
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool: reports=list(pool.map(install,SOURCES.items()))
    (ROOT/"upstream-lock.json").write_text(json.dumps(reports,indent=2,ensure_ascii=False))
    if any(r["status"]!="installed-reference-bundle" for r in reports):raise SystemExit(1)
