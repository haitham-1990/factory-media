"""Search four public sources and retain raw rights information. Search is not clearance."""
import json, pathlib, urllib.request as u, urllib.parse as p, concurrent.futures, argparse, time
def fetch(url,limit=16000000):
    with u.urlopen(u.Request(url,headers={"User-Agent":"EditorialMediaHunter/2.0 (manual rights review)","Accept":"*/*"}),timeout=25) as r:
        data=r.read(limit+1)
        if len(data)>limit:raise ValueError("response too large")
        return data
def query(base,params):return base+"?"+p.urlencode(params)
def get(url):return json.loads(fetch(url,4_000_000))
def search(q):
    urls={
     "openverse":query("https://api.openverse.org/v1/images/",{"q":q,"license":"cc0,pdm,by,by-sa","page_size":10}),
     "wikimedia":query("https://commons.wikimedia.org/w/api.php",{"action":"query","format":"json","generator":"search","gsrsearch":q,"gsrnamespace":6,"gsrlimit":10,"prop":"imageinfo","iiprop":"url|extmetadata|mime"}),
     "archive":query("https://archive.org/advancedsearch.php",{"q":q+" AND (mediatype:movies OR mediatype:image OR mediatype:audio)","fl[]":["identifier","title","creator","licenseurl","mediatype"],"output":"json","rows":10}),
     "nasa":query("https://images-api.nasa.gov/search",{"q":q,"page_size":10})}
    # Repeated archive fields need doseq.
    urls["archive"]="https://archive.org/advancedsearch.php?"+p.urlencode({"q":q+" AND (mediatype:movies OR mediatype:image OR mediatype:audio)","fl[]":["identifier","title","creator","licenseurl","mediatype"],"output":"json","rows":10},doseq=True)
    def one(pair):
        k,url=pair
        try:return k,{"status":"ok","query_url":url,"raw":get(url),"rights_status":"manual-review-required"}
        except Exception as e:return k,{"status":"error","query_url":url,"error":str(e)}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:return dict(pool.map(one,urls.items()))
def nasa_demo(out):
    # Exact asset IDs previously verified against NASA metadata; never infer from query ranking.
    entries=[("earthrise.jpg","as08-14-2383"),("crew.jpg","6972224"),("van.jpg","6971886")]
    root=pathlib.Path("public");root.mkdir(exist_ok=True)
    ledger=[]
    for name,ident in entries:
        data=get(query("https://images-api.nasa.gov/search",{"nasa_id":ident}))
        items=data["collection"]["items"];it=next(i for i in items if i["data"][0]["nasa_id"].lower()==ident.lower())
        meta=it["data"][0];url=next(l["href"] for l in it["links"] if l.get("render")=="image")
        # Use the known NASA large rendition when available; fall back to indexed image.
        large="https://images-assets.nasa.gov/image/"+ident+"/"+ident+"~large.jpg"
        try:raw=fetch(large);url=large
        except Exception:raw=fetch(url)
        if raw[:2]!=b'\xff\xd8':raise ValueError("Unexpected file format")
        (root/name).write_bytes(raw)
        ledger.append({"file":name,"nasa_id":ident,"source_url":"https://images.nasa.gov/details/"+ident,"asset_url":url,"credit":"NASA / William Anders" if name=="earthrise.jpg" else "NASA","license":"NASA usage guidelines; no blanket clearance for third-party works","publication_status":"manual-rights-review-required","modifications":"cropping, color adjustment, animation","metadata":meta})
    (out/"archive-ledger.json").write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--query");parser.add_argument("--demo",action="store_true");parser.add_argument("--out",default="out")
    args=parser.parse_args();out=pathlib.Path(args.out);out.mkdir(parents=True,exist_ok=True)
    if args.query:
        results=search(args.query);(out/"media-candidates.json").write_text(json.dumps(results,indent=2,ensure_ascii=False))
        print("MEDIA",json.dumps({k:v["status"] for k,v in results.items()}))
    if args.demo:nasa_demo(out)
