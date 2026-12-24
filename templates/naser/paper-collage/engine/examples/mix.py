import subprocess
S='/path/to/work';C=S+'/col/sfx/';T=S+'/thr/sfx/';B=S+'/bur/'
L=[(B+'caravan.mp3',0,8.4,.42),(B+'caravan.mp3',9.4,2.2,.3),(B+'caravan.mp3',53.0,2.9,.34),(C+'whoosh.mp3',1.7,1.4,.22),(C+'whoosh.mp3',8.4,1.4,.38),(C+'whoosh.mp3',15.85,1.3,.3),(C+'whoosh.mp3',18.35,1.3,.24),(C+'whoosh.mp3',26.95,1.4,.1),(C+'whoosh.mp3',55.3,1.2,.22),(C+'whoosh.mp3',61.35,1.2,.3),
(T+'twang.mp3',5.65,1,.22)]+[(C+'drop.mp3',x,1,.3) for x in(6.95,7.45,7.95)]+[(C+'ptap.mp3',x,.6,.3) for x in(9.3,9.43,9.55,16.75,16.95,17.2,40.4,40.53,40.66,40.79)]+[(C+'swish.mp3',x,.8,.2) for x in(1.3,10.5,14.7,19.85,28.8,35.5,54.3,57.4,63.2)]+[
(B+'falaj.mp3',14.55,1.7,.45),(B+'falaj.mp3',21.95,3,.45),(B+'falaj.mp3',46.55,5.5,.4),(C+'boom.mp3',26.86,1.0,.05),(B+'clink.mp3',31.35,2,.24),(B+'clink.mp3',32.9,2,.2),(B+'clink.mp3',34.4,2,.2),(C+'stamp.mp3',35.5,.8,.3),(B+'clink.mp3',37.6,1.4,.35),(C+'boom.mp3',38.93,2,.17),
(C+'tear.mp3',42.0,.8,.3),(C+'tear.mp3',44.35,.8,.3),(C+'water_up.mp3',46.5,1.5,.22),(C+'shimmer.mp3',51.4,1.2,.2),(C+'rush.mp3',52.3,1.1,.3),(T+'train.mp3',56.05,3,.42),(T+'train.mp3',58.7,2.8,.3),(T+'train.mp3',61.2,1.3,.42),(T+'wind.mp3',62.2,2,.16),(T+'wind.mp3',64.2,2,.14),(C+'swish.mp3',66.2,.8,.25),(C+'tear.mp3',68.5,.8,.25)]
L=[(f,t+36 if t>=61.9 else t,d,v) for f,t,d,v in L]
L+=[(C+'boom.mp3',63.9,1.2,.16),(C+'whoosh.mp3',64.6,1.3,.2),(C+'boom.mp3',66.8,1.4,.12),(C+'whoosh.mp3',72.15,1.2,.24),(T+'twang.mp3',72.3,1,.2),(C+'whoosh.mp3',73.1,1.0,.22),(C+'drop.mp3',73.72,1.2,.55),(B+'falaj.mp3',73.8,5.2,.3),(C+'water_up.mp3',73.8,1.5,.2),
(B+'caravan.mp3',78.95,2.9,.36),(C+'whoosh.mp3',78.95,1.3,.3),(C+'boom.mp3',80.05,1.0,.14),(T+'truck.mp3',86.1,2.2,.4),(T+'truck.mp3',88.2,3.2,.13),(C+'tear.mp3',91.5,.9,.3),(C+'whoosh.mp3',97.5,1.2,.26),(C+'shimmer.mp3',96.15,1.2,.18)]
L+=[(C+'ptap.mp3',x,.6,.26) for x in(65.0,65.65,74.95,75.09,75.23,91.85,92.55,93.35)]+[(C+'swish.mp3',x,.8,.2) for x in(62.25,67.0,70.15,75.0,80.2,82.0,84.95,87.75,89.45,94.05,95.2,95.65,96.15)]+[(C+'ptap.mp3',68.4+k*.145,.35,.12) for k in range(12)]+[(C+'ptap.mp3',83.9+k*.1,.35,.15) for k in range(10)]+[(C+'stamp.mp3',77.75,.8,.26)]
a=['ffmpeg','-v','error','-y','-i',B+'voice2.wav'];fc='[0]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=107.5[v];'
for i,(f,t,d,v) in enumerate(L,1):
    a+=['-i',f];fc+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},afade=t=in:st=0:d=0.02,afade=t=out:st={max(0,d-.35):.2f}:d=0.35,volume={v},adelay={int(t*1000)}:all=1[s{i}];'
fc+='[v]'+''.join(f'[s{i}]' for i in range(1,len(L)+1))+f'amix=inputs={len(L)+1}:normalize=0,atrim=0:107.5,loudnorm=I=-16:TP=-1.5:LRA=11[o]'
subprocess.run(a+['-filter_complex',fc,'-map','[o]','-ar','48000','mix2.wav'],check=True)
