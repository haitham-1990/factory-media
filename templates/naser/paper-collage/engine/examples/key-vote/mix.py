import numpy as np,subprocess,json,os
S='..';SR=48000;N=int(39.9*SR)
D={'lock':'sfx','creak':'sfx','ratchet':'sfx','caravan':S+'/bur','clink':S+'/bur','falaj':S+'/bur'}
for x in 'boom ptap riser rush shimmer stamp swish tear whoosh drop lights'.split():D[x]=S+'/col/sfx'
for x in 'train truck steps wind twang horn'.split():D[x]=S+'/thr/sfx'
def ld(p,sp=1.0):
    af=['-af',f'asetrate={int(SR*sp)},aresample={SR}'] if sp!=1 else []
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),*af,'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
C={}
def g(n,sp=1.0):
    if (n,sp) not in C:C[n,sp]=ld(f'{D[n]}/{n}.mp3',sp)
    return C[n,sp]
bus=np.zeros((N,2),np.float32)
def on(a,th=.25):
    m=np.abs(a);return int(np.argmax(m>th*m.max()))
def put(n,t,db,align='on',dur=None,fi=.005,fo=.12,pan=0,sp=1.0,off=0.0):
    a=g(n,sp).copy()
    if align=='on':s=max(0,on(a)-int(.012*SR));a=a[s:]
    elif align=='peak':
        k=int(np.argmax(np.abs(a)));t=t-k/SR
        if t<0:a=a[int(-t*SR):];t=0
    if off:a=a[int(off*SR):]
    if dur:a=a[:int(dur*SR)]
    a=a/np.abs(a).max()*10**(db/20)
    n1=min(len(a)//2,int(fi*SR));n2=min(len(a)//2,int(fo*SR))
    if n1:a[:n1]*=np.linspace(0,1,n1)
    if n2:a[-n2:]*=np.linspace(1,0,n2)
    i=int(t*SR);a=a[:max(0,N-i)];L=np.cos((pan+1)*np.pi/4)*1.2;R=np.sin((pan+1)*np.pi/4)*1.2
    bus[i:i+len(a),0]+=a*L;bus[i:i+len(a),1]+=a*R
# المشهد الأول: المفتاح والقفل
put('whoosh',.30,-20,'peak',pan=.4);put('lock',.62,-7);put('ratchet',.92,-16,dur=.45)
put('boom',1.70,-13,dur=1.4);put('creak',1.72,-14,dur=1.35);put('shimmer',1.95,-22)
put('boom',3.26,-6,dur=1.3);put('stamp',3.26,-9);put('whoosh',3.62,-13,'peak')
# الجدار
for i,t in enumerate(np.linspace(3.9,5.0,9)):put('ptap',t,-24+(i%2)*2,pan=-.7+1.4*i/8,sp=1+.05*(i%3))
put('swish',4.3,-22);put('swish',7.0,-20);put('whoosh',7.15,-17,'peak')
put('ratchet',7.35,-16,dur=1.0);put('ratchet',8.6,-13,dur=.95);put('ratchet',9.78,-11,dur=.95);put('rush',7.4,-20,dur=3.4,fi=.4,fo=.5);[put('swish',x,-15) for x in(8.42,9.6)];[put('ptap',x,-13) for x in(8.28,9.46,10.64)]
for i,t in enumerate(np.linspace(9.0,10.6,14)):put('ptap',t,-15,pan=(-.5,.5)[i%2],sp=1.12)
put('whoosh',10.92,-12,'peak')
# عبري والبريمي
put('creak',11.4,-14,dur=.95);put('clink',11.4,-20,dur=.5);put('truck',11.6,-15,dur=1.35,fo=.4);put('shimmer',11.55,-22)
put('whoosh',12.72,-18,'peak',pan=-.4);put('creak',12.86,-15,dur=1.0,sp=1.06);put('shimmer',13.0,-23);put('falaj',13.0,-26,dur=1.8,fo=.6)
put('whoosh',14.25,-12,'peak');put('caravan',14.5,-16,'raw',dur=2.2,fi=.3,fo=.4)
put('train',16.6,-12,'raw',dur=1.5,fi=.12,fo=.5,pan=.1);put('whoosh',16.7,-18,'peak')
# المفتاح بيدك والمدار
put('whoosh',18.15,-14,'peak');put('swish',18.5,-20);put('shimmer',18.95,-20);put('whoosh',20.1,-16,'peak',pan=-.4)
put('lock',21.2,-11,dur=.5);put('riser',21.60,-18,'peak');put('tear',21.62,-6);put('boom',21.68,-10,dur=1.5)
# الأصوات تدفع الباب
put('swish',22.42,-22);put('swish',23.4,-22)
for i,t in enumerate((24.55,24.95,25.35,25.75,26.1,26.55,26.85,27.15,27.45)):
    put('ptap',t,-13,pan=(-.4,.4)[i%2]);put('boom',t,-19+i*.6,dur=.45);put('swish',t-.18,-24)
put('creak',26.12,-20,dur=.7);put('creak',27.72,-13,dur=1.5);put('boom',27.76,-11,dur=1.6);put('shimmer',28.1,-18)
# التقويم
for t in (29.4,29.56,29.72):put('ptap',t,-13);put('swish',t,-22)
put('stamp',29.95,-8);put('boom',29.95,-18,dur=.7)
# السباق
put('whoosh',31.22,-14,'peak')
for i,t in enumerate((32.2,32.65,33.1,33.55,34.0,34.45)):put('swish',t-.2,-19,pan=(.6,-.6)[i%2]);put('ptap',t,-17,pan=(.4,-.4)[i%2])
put('creak',33.9,-20,dur=1.0)
# الجدار المضيء
put('whoosh',34.78,-14,'peak')
for i,t in enumerate(np.concatenate([np.linspace(35.0,36.8,8),np.linspace(36.95,37.75,9)])):put('ptap',t,-22+i*.4,pan=-.6+1.2*((i*5)%8)/7,sp=1.0+.02*i)
put('riser',37.9,-15,'peak');put('boom',37.95,-10,dur=1.7,fo=.8);put('shimmer',38.0,-16)
v=ld('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N]
# خفض المؤثرات تحت الكلام
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'));sp=np.clip(e/.03,0,1)
k=np.ones(4800)/4800;sp=np.convolve(sp,k,'same');duck=10**(-5*sp/20)*1.4
fx=bus*duck[:,None]
def rms(x,m):return 20*np.log10(np.sqrt(np.mean(x[m]**2))+1e-9)
m=e>.03;print('voice rms',rms(v,m),'fx under speech',rms(fx.mean(1),m),'peak fx',20*np.log10(np.abs(fx).max()))
out=np.stack([v,v],1)+fx
(np.clip(out,-4,4)).astype('<f4').tofile('mix.f32')
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i mix.f32 -af "alimiter=limit=0.85:level=false" -c:a pcm_s16le mix.wav',shell=True,check=True)
