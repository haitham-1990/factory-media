"""Cutout Pro: original-resolution alpha, selective masks and foreground color recovery.
CPU-first. No remote model code, paid API, invented background or automatic publication.
"""
import argparse,json,pathlib,time,hashlib
import numpy as np
from PIL import Image,ImageOps,ImageDraw
from scipy.ndimage import binary_erosion,binary_dilation
from pymatting import estimate_alpha_cf,estimate_foreground_ml

def load(path):
    im=ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if im.width*im.height>40_000_000:raise ValueError("image exceeds 40 MP safety bound")
    return im
def resize_alpha(alpha,size):
    return np.asarray(Image.fromarray(np.uint8(np.clip(alpha,0,1)*255)).resize(size,Image.Resampling.LANCZOS),dtype=np.float64)/255
def trimap(alpha,radius):
    fg=binary_erosion(alpha>=.95,iterations=radius)
    bg=~binary_dilation(alpha>.05,iterations=radius)
    if not fg.any() or not bg.any():raise ValueError("mask needs both foreground and background; supply corrected mask")
    t=np.full(alpha.shape,.5);t[fg]=1;t[bg]=0
    return t
def matting(im,alpha,method="pymatting",radius=5,max_side=1200):
    small=im.copy();small.thumbnail((max_side,max_side),Image.Resampling.LANCZOS)
    a=resize_alpha(alpha,small.size)
    t=trimap(a,max(1,round(radius*small.width/im.width)))
    if method=="vitmatte":
        import torch
        from transformers import VitMatteImageProcessor,VitMatteForImageMatting
        from huggingface_hub import model_info
        model_id="hustvl/vitmatte-small-composition-1k"
        revision=model_info(model_id).sha
        proc=VitMatteImageProcessor.from_pretrained(model_id,revision=revision)
        model=VitMatteForImageMatting.from_pretrained(model_id,revision=revision,use_safetensors=True).eval()
        inputs=proc(images=small,trimaps=Image.fromarray(np.uint8(t*255)),return_tensors="pt")
        with torch.inference_mode():a=model(**inputs).alphas[0,0].cpu().numpy()[:small.height,:small.width]
        a=np.where(t==0,0,np.where(t==1,1,a))
    else:
        a=estimate_alpha_cf(np.asarray(small,dtype=np.float64)/255,t)
        revision=None
    a=np.clip(a,0,1)
    # Preserve high-resolution original colors; solve foreground edge colors on bounded working grid.
    foreground=estimate_foreground_ml(np.asarray(small,dtype=np.float64)/255,a)
    final_alpha=resize_alpha(a,im.size)
    recovered=np.asarray(Image.fromarray(np.uint8(np.clip(foreground,0,1)*255)).resize(im.size,Image.Resampling.BICUBIC),dtype=np.float64)
    original=np.asarray(im,dtype=np.float64)
    weight=np.clip((1-final_alpha)*2,0,1)[...,None]
    # Only edge colors are modified, never opaque interior pixels.
    rgb=np.where(final_alpha[...,None]>.995,original,original*(1-weight)+recovered*weight)
    rgba=Image.fromarray(np.uint8(np.clip(rgb,0,255))).convert("RGBA")
    rgba.putalpha(Image.fromarray(np.uint8(final_alpha*255)))
    return rgba,Image.fromarray(np.uint8(t*255)),revision
def segment(im,model,box=None):
    if model=="sam2":
        if box is None:raise ValueError("SAM2 requires reviewed --box x1 y1 x2 y2")
        import torch
        from transformers import Sam2Processor,Sam2Model
        from huggingface_hub import model_info
        mid="facebook/sam2.1-hiera-tiny";rev=model_info(mid).sha
        proc=Sam2Processor.from_pretrained(mid,revision=rev)
        net=Sam2Model.from_pretrained(mid,revision=rev,use_safetensors=True).eval()
        inputs=proc(images=im,input_boxes=[[box]],return_tensors="pt")
        with torch.inference_mode():result=net(**inputs)
        masks=proc.post_process_masks(result.pred_masks.cpu(),inputs["original_sizes"])[0]
        best=int(result.iou_scores[0,0].argmax())
        a=masks[0,best].numpy().astype(float)
        return a,rev
    from rembg import new_session,remove
    s=new_session(model,providers=["CPUExecutionProvider"])
    mask=remove(im,session=s,only_mask=True).convert("L")
    return np.asarray(mask,dtype=np.float64)/255,None
def proof(im,rgba,path):
    w,h=im.size; scale=min(1,700/w,700/h);size=(int(w*scale),int(h*scale))
    preview=rgba.resize(size,Image.Resampling.LANCZOS)
    W,H=size; board=Image.new("RGB",(W*2,H*2+64),"#e9e5dd")
    d=ImageDraw.Draw(board)
    for i,(color,label) in enumerate([("#f5f1e7","LIGHT"),("#132c35","DARK"),("#d9a64a","COLOR"),(None,"ORIGINAL")]):
        x=i%2*W;y=i//2*(H+32)
        d.text((x+8,y+8),label,fill="#132c35")
        bg=Image.new("RGB",size,color or "white")
        if color:bg.paste(preview,(0,0),preview)
        else:bg=im.resize(size,Image.Resampling.LANCZOS)
        board.paste(bg,(x,y+32))
    board.save(path,quality=95)
def run(args):
    im=load(args.source);out=pathlib.Path(args.out);out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic()
    if args.mask:
        m=Image.open(args.mask).convert("L")
        if m.size!=im.size:raise ValueError("mask must match EXIF-corrected source size")
        a=np.asarray(m,dtype=np.float64)/255;revision=None
    else:a,revision=segment(im,args.model,args.box)
    if not np.isfinite(a).all() or a.max()<.5 or a.min()>.5:raise ValueError("invalid or near-empty mask")
    raw=im.convert("RGBA");raw.putalpha(Image.fromarray(np.uint8(a*255)));raw.save(out/"raw.png")
    if args.refine=="none":result=raw;matte_rev=None
    else:
        result,t,matte_rev=matting(im,a,args.refine,args.radius,args.max_side)
        t.save(out/"trimap.png")
    result.save(out/"foreground.png")
    alpha=result.getchannel("A");bbox=alpha.getbbox()
    if not bbox:raise ValueError("empty output")
    result.crop(bbox).save(out/"cutout.png")
    proof(im,result,out/"proof.jpg")
    aa=np.asarray(alpha)
    report={"status":"technical-pass","source_sha256":hashlib.sha256(pathlib.Path(args.source).read_bytes()).hexdigest(),"size":im.size,"bbox":bbox,"model":"manual-mask" if args.mask else args.model,"model_revision":revision,"refine":args.refine,"matting_revision":matte_rev,"working_max_side":args.max_side,"seconds":round(time.monotonic()-start,2),"opaque_pixels":int((aa==255).sum()),"transparent_pixels":int((aa==0).sum()),"soft_edge_pixels":int(((aa>0)&(aa<255)).sum()),"review":"visual approval required; no ground-truth accuracy claim"}
    (out/"report.json").write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("source");p.add_argument("--mask");p.add_argument("--model",choices=["u2netp","birefnet-general-lite","birefnet-general","sam2"],default="birefnet-general-lite");p.add_argument("--box",type=int,nargs=4);p.add_argument("--refine",choices=["none","pymatting","vitmatte"],default="pymatting");p.add_argument("--radius",type=int,default=5);p.add_argument("--max-side",type=int,default=1200);p.add_argument("--out",default="cutout-output");run(p.parse_args())
