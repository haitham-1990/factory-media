"""Mask-assisted real-photo layer preparation: no generative inpainting.
Use a user-reviewed grayscale mask, or a region threshold for black-background archive photos.
This tool is not general automatic object segmentation. Review every output at full size.
"""
import argparse,json,pathlib
from PIL import Image,ImageChops,ImageFilter,ImageOps
def split(src,mask,out,region=None,threshold=16):
    im=Image.open(src).convert("RGB")
    if mask:
        alpha=Image.open(mask).convert("L")
        if alpha.size!=im.size:raise ValueError("mask dimensions must equal photo dimensions")
    else:
        if not region:raise ValueError("supply mask or explicit region")
        alpha=Image.new("L",im.size,0)
        crop=im.crop(region).convert("L").point(lambda p:255 if p>=threshold else 0)
        alpha.paste(crop,region[:2])
    alpha=alpha.filter(ImageFilter.GaussianBlur(.65))
    box=alpha.getbbox()
    if box is None:raise ValueError("empty mask")
    foreground=im.copy().convert("RGBA");foreground.putalpha(alpha)
    out.mkdir(parents=True,exist_ok=True)
    foreground.save(out/"foreground.png")
    foreground.crop(box).save(out/"cutout.png")
    # Black matte is explicit, not generated content. Suitable only when the photographed background is black.
    bg=Image.composite(Image.new("RGB",im.size,"black"),im,alpha)
    bg.save(out/"background.png")
    manifest={"source":str(src),"size":im.size,"cutout_bounds":box,"method":"reviewed-mask" if mask else "region-luminance-threshold","background":"black matte only; no reconstruction","publication_label":"animated composite / visual illustration"}
    (out/"layers.json").write_text(json.dumps(manifest,indent=2))
    return manifest
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("source");p.add_argument("--mask");p.add_argument("--region",nargs=4,type=int);p.add_argument("--threshold",type=int,default=16);p.add_argument("--out",default="layers")
    a=p.parse_args();print(json.dumps(split(a.source,a.mask,pathlib.Path(a.out),tuple(a.region) if a.region else None,a.threshold)))
