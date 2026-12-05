"""Local CPU image mask test: no cloud API. Model license needs separate publication clearance."""
import pathlib, json, urllib.request, urllib.parse, io, hashlib, importlib.metadata, os
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from rembg import new_session,remove
from pymatting import estimate_alpha_cf
from scipy.ndimage import binary_erosion,binary_dilation
out=pathlib.Path("collage-tools-output");out.mkdir(exist_ok=True)
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"VOX Studio cutout test/1.0"}),timeout=30) as r:
        return r.read(15000000)
ident="6972224"
data=json.loads(get("https://images-api.nasa.gov/search?"+urllib.parse.urlencode({"nasa_id":ident})))
item=next(i for i in data["collection"]["items"] if i["data"][0]["nasa_id"]==ident)
url=next(l["href"] for l in item["links"] if l.get("render")=="image")
im=Image.open(io.BytesIO(get(url))).convert("RGB")
im.thumbnail((640,640),Image.Resampling.LANCZOS);im.save(out/"source.jpg")
# Explicitly choose the lightweight local model, not a cloud API or commercial BRIA default.
session=new_session("u2netp",providers=["CPUExecutionProvider"])
mask=remove(im,session=session,only_mask=True).convert("L")
mask.save(out/"rembg-mask.png")
a=np.asarray(mask)/255.
assert np.max(a)>.8 and np.min(a)<.2,"empty mask"
rgba=im.convert("RGBA");rgba.putalpha(mask);rgba.save(out/"rembg-cutout.png")
fg=binary_erosion(a>.85,iterations=4)
bg=~binary_dilation(a>.15,iterations=5)
assert fg.any() and bg.any(),"trimap missing known foreground or background"
tri=np.full(a.shape,.5);tri[fg]=1.;tri[bg]=0.
Image.fromarray(np.uint8(tri*255)).save(out/"trimap.png")
alpha=estimate_alpha_cf(np.asarray(im,dtype=np.float64)/255.,tri)
assert np.isfinite(alpha).all() and np.max(alpha)>.9 and np.min(alpha)<.1
refined=im.convert("RGBA");refined.putalpha(Image.fromarray(np.uint8(np.clip(alpha,0,1)*255)));refined.save(out/"refined.png")
w,h=im.size;proof=Image.new("RGB",(3*w,2*(h+40)),"#f0ede6");draw=ImageDraw.Draw(proof)
for i,(pic,title) in enumerate([(im,"Original NASA"),(rgba,"Rembg / dark"),(refined,"PyMatting / dark"),(mask.convert("RGB"),"Mask"),(rgba,"Rembg / light"),(refined,"PyMatting / light")]):
    x=i%3*w;y=i//3*(h+40);b=Image.new("RGB",(w,h),"#132C35" if i in (1,2) else "#f5e4ca")
    if pic.mode=="RGBA":b.paste(pic,(0,0),pic)
    else:b.paste(pic,(0,0))
    proof.paste(b,(x,y+35));draw.text((x+10,y+10),title,fill="#132C35")
proof.save(out/"proof.jpg",quality=95)
models=list(pathlib.Path(os.environ.get("U2NET_HOME","/tmp/vox-u2net")).glob("*.onnx"))
report={"status":"PASS","rembg":importlib.metadata.version("rembg"),"pymatting":importlib.metadata.version("pymatting"),"model":"u2netp","model_sources":["https://github.com/xuebinqin/U-2-Net","https://github.com/danielgatis/rembg"],"weight_rights":"test only; verify specific ONNX weight license before commercial publication","models":[{"name":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in models],"image_source":url,"nasa_metadata":item["data"][0],"dimensions":im.size,"refined_alpha_range":[float(alpha.min()),float(alpha.max())],"soft_edge_pixels":int(((alpha>.02)&(alpha<.98)).sum()),"note":"Numerical pass is not visual approval"}
(out/"test-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False))
print("CUTOUT_QC_PASS",report["dimensions"],report["soft_edge_pixels"])
