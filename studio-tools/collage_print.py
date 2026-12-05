"""Original print treatments for real RGBA photographic cutouts; preserves alpha.
No synthetic replacement photography. Use a reviewed segmentation mask first.
Requires Pillow and NumPy. CLI: python collage_print.py input.png output_dir
"""
import argparse, pathlib, numpy as np
from PIL import Image, ImageDraw, ImageOps
INK=(25,37,43); PAPER=(242,232,208)
def rgba(im):return ImageOps.exif_transpose(im).convert("RGBA")
def duotone(im,ink=INK,paper=PAPER):
    im=rgba(im);gray=np.asarray(im.convert("L"),dtype=np.float32)/255
    t=np.clip((gray-.05)/.90,0,1)**.88
    rgb=np.rint(np.array(ink)[None,None,:]*(1-t[:,:,None])+np.array(paper)[None,None,:]*t[:,:,None]).astype("uint8")
    return Image.fromarray(np.dstack([rgb,np.asarray(im.getchannel("A"))]))
def halftone(im,step=9,ink=INK,paper=PAPER):
    im=rgba(im);w,h=im.size
    if step<4:raise ValueError("step must be >=4")
    gray=im.convert("L").resize((max(1,(w+step-1)//step),max(1,(h+step-1)//step)),Image.Resampling.BOX)
    dots=Image.new("RGB",(w*2,h*2),paper);d=ImageDraw.Draw(dots)
    for y in range(gray.height):
        for x in range(gray.width):
            radius=step*1.12*((255-gray.getpixel((x,y)))/255)**.5
            cx=(x+.5)*step*2;cy=(y+.5)*step*2
            d.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),fill=ink)
    out=dots.resize((w,h),Image.Resampling.LANCZOS).convert("RGBA");out.putalpha(im.getchannel("A"));return out
def proof(images):
    width,height=440,460; out=Image.new("RGB",(width*3,height*3),(232,228,220))
    for row,color in enumerate([(246,242,232),(24,29,35),(171,42,40)]):
        for col,im in enumerate(images):
            tile=Image.new("RGBA",(width,height),color+(255,));pic=im.copy();pic.thumbnail((width-48,height-48),Image.Resampling.LANCZOS)
            tile.alpha_composite(pic,((width-pic.width)//2,(height-pic.height)//2))
            out.paste(tile.convert("RGB"),(width*col,height*row))
    return out
def run(source,dest,step=9):
    dest=pathlib.Path(dest);dest.mkdir(parents=True,exist_ok=True)
    im=rgba(Image.open(source));im.thumbnail((1800,1800),Image.Resampling.LANCZOS)
    a=im.getchannel("A");assert a.getextrema()[0]<255 and a.getextrema()[1]>0,"requires nonempty transparent cutout"
    variants=[im,duotone(im),halftone(im,step)]
    for name,v in zip(["original","duotone","halftone"],variants):
        assert v.mode=="RGBA" and v.size==im.size and v.getchannel("A").tobytes()==a.tobytes()
        v.save(dest/(name+".png"))
    proof(variants).save(dest/"edge-proof.jpg",quality=94)
    print("PASS: 3 RGBA variants preserve alpha; 9 proof cells")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("source");p.add_argument("dest");p.add_argument("--step",type=int,default=9);a=p.parse_args();run(a.source,a.dest,a.step)
