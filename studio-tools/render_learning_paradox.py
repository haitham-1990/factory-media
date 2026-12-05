import io, os, pathlib, urllib.request, urllib.parse, json, random, math
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
out=pathlib.Path("out");out.mkdir(exist_ok=True)
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"VOXEditorialStudio/1.0 (public domain photo credit and educational design)"})
    with urllib.request.urlopen(req,timeout=45) as r:return r.read()
title="Studying.jpg"
q=urllib.parse.urlencode({"action":"query","titles":"File:"+title,"prop":"imageinfo","iiprop":"url|extmetadata","iiurlwidth":1600,"format":"json"})
info=next(iter(json.loads(get("https://commons.wikimedia.org/w/api.php?"+q))["query"]["pages"].values()))["imageinfo"][0]
lic=info["extmetadata"]["LicenseShortName"]["value"]
assert "Public domain" in lic or "CC0" in lic,lic
try: raw=get(info.get("thumburl",info["url"]))
except Exception: raw=get(info["url"])
photo=ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
W,H=1200,900
rng=random.Random(251)
paper=Image.new("RGB",(W,H),(246,238,220))
noise=Image.effect_noise((W,H),12).convert("L")
grain=ImageOps.colorize(noise,(223,211,190),(255,250,238))
paper=Image.blend(paper,grain,.34)
d=ImageDraw.Draw(paper)
for i in range(160):
    x,y=rng.randrange(W),rng.randrange(H)
    d.line((x,y,x+rng.randint(1,5),y+rng.randint(-1,2)),fill=(227,217,198),width=1)
# Documentary photo in an irregular torn-paper clipping, no synthetic photographic content.
pw,ph=660,570
pic=ImageOps.fit(photo,(pw,ph),method=Image.Resampling.LANCZOS,centering=(.5,.46))
pic=Image.blend(pic,ImageOps.colorize(ImageOps.grayscale(pic),(33,43,39),(255,243,222)),.24)
border=Image.new("L",(pw,ph),0); b=ImageDraw.Draw(border)
pts=[(x,8+rng.randint(-5,5)) for x in range(5,pw-5,13)]+[(pw-8+rng.randint(-4,4),y) for y in range(5,ph-5,13)]+[(x,ph-9+rng.randint(-5,5)) for x in range(pw-6,4,-13)]+[(8+rng.randint(-5,5),y) for y in range(ph-6,4,-13)]
b.polygon(pts,fill=255)
clip=pic.convert("RGBA");clip.putalpha(border)
clip=clip.rotate(3.2,resample=Image.Resampling.BICUBIC,expand=True)
# Soft shadow only under the photo.
shadow=Image.new("RGBA",clip.size,(38,33,24,0));shadow.putalpha(clip.getchannel("A").point(lambda a:int(a*.18)).filter(ImageFilter.GaussianBlur(7)))
paper=paper.convert("RGBA");paper.alpha_composite(shadow,(-7,253));paper.alpha_composite(clip,(-13,244))
d=ImageDraw.Draw(paper)
fontroot="/usr/share/fonts/truetype/noto/"
def font(size,bold=False):return ImageFont.truetype(fontroot+("NotoSansArabic-Bold.ttf" if bold else "NotoSansArabic-Regular.ttf"),size)
ink="#12323B";teal="#207D7F";orange="#D75B20"
def ar(s,x,y,size,color=ink,bold=False):
    f=font(size,bold);box=d.textbbox((x,y),s,font=f,anchor="rt",direction="rtl",language="ar")
    assert box[0]>=20 and box[2]<=W-20,(s,box)
    d.text((x,y),s,font=f,fill=color,anchor="rt",direction="rtl",language="ar")
ar("مفارقة في التعليم",1128,83,34,teal,True)
ar("تشعر أنك",1128,166,75,ink,True)
ar("تعلّمت أكثر؟",1128,264,75,ink,True)
# Paper accent behind just the key conclusion, not a recurring frame.
f=font(58,True); bb=d.textbbox((1128,433),"ليس بالضرورة",font=f,anchor="rt",direction="rtl",language="ar")
d.polygon([(bb[0]-17,bb[1]+1),(bb[2]+10,bb[1]-6),(bb[2]+6,bb[3]+9),(bb[0]-10,bb[3]+13)],fill="#E9B17D")
ar("ليس بالضرورة",1128,433,58,ink,True)
ar("التعلّم الفعلي",1128,565,43,ink,True)
ar("لا يُقاس بالشعور وحده.",1128,632,35,ink)
ar("دراسة تجريبية",1128,747,27,teal,True)
d.text((1128,807),"PNAS · 2019",font=ImageFont.truetype(fontroot+"NotoSans-Regular.ttf",23),fill=ink,anchor="rt")
# The credit is unique to this specific photo, not a recurring footer.
d.text((35,866),"Photo: Gnarlycraig / Wikimedia Commons · public domain",font=ImageFont.truetype(fontroot+"NotoSans-Regular.ttf",15),fill="#59564A",anchor="lt")
paper.convert("RGB").save(out/"learning-paradox.png",optimize=True)
(out/"source.json").write_text(json.dumps({"photo":title,"license":lic,"source":info["descriptionurl"],"study":"https://doi.org/10.1073/pnas.1821936116","note":"Illustrative image; not a photo of study participants."},ensure_ascii=False,indent=2))
