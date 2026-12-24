import sys; sys.path.insert(0,'/path/to/engine')
from cards import make
from collage_engine import *
make('/path/to/project',{'a1':('s','سطر تمهيد من أربع كلمات',56),'a2':('t','كلمة المفتاح',150),'a3':('g','أكثر من <b>٣٧٠</b> مشروعًا',88)},series='عُمان القادمة',dot='#C9805F')
init('/path/to/project')
def one(t):
    f=G['bgC'].copy();cv2.circle(f,(700,760),180,(88,168,216),-1,cv2.LINE_AA);stand(f,'palms',200,1240,800);band(f,1230-edge(XS+t*40,5,(2,4,6,0)),SAND);stand(f,'camel0',mix(300,700,P(t,0,2)),1400,560);slip(f,'a1',t,.1,1.8,300,rot=-1.5);slip(f,'a2',t,.4,1.8,460,rot=1.3);return f
def two(t):
    f=G['bgT'].copy();stand(f,'fort',540,1230,900,pop(t,2.0));band(f,1210-edge(XS,8,(2,4,6,0)),SAND);number(f,int(370*P(t,2.1,3.0)),500,480,1.3) if t<3.1 else None;slip(f,'a3',t,3.1,4.4,480,rot=1.2);return f
def scene(t):
    if t<1.8:return one(t)
    if t<2.4:return reveal_up(one(t),two(t),mix(H+60,-60,io(P(t,1.8,2.4)))-edge(XS,72,(3,8,20,10)))
    if t<4.6:return two(t)
    return I['end'][0][...,:3].copy()
ts=[.2,1.0,1.6,2.05,2.2,2.6,3.4,4.8]
run(scene,dur=6,end=4.6,fast=[(1.8,2.4,4)],frames=[int(x*30+.001) for x in ts]);sheet(ts,'/path/to/project/sheet.jpg',4)
