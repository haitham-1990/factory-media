"""Original deterministic sound presets; no external audio or voice cloning."""
import math, wave, pathlib, random, struct
RATE=48000
out=pathlib.Path("public/sfx");out.mkdir(parents=True,exist_ok=True)
def synth(family,i):
    rng=random.Random(20261205+i+sum(map(ord,family))*100)
    duration={"whoosh":.36+i*.055,"impact":.32+i*.045,"tick":.09+i*.016,"riser":.7+i*.14,"ambient":4+i*.25}[family]
    n=int(RATE*duration);prev=0.;samples=[];phase=0.
    for k in range(n):
        t=k/RATE;p=k/max(1,n-1);noise=rng.uniform(-1,1)
        prev=.94*prev+.06*noise
        if family=="whoosh":
            env=math.sin(math.pi*p)**(1+i*.13);val=(noise-prev)*.24+prev*.85+math.sin(2*math.pi*(160*t+(70+i*12)*t*t))*.07
        elif family=="impact":
            env=(1-math.exp(-t*800))*math.exp(-t*(9+i*.6));val=.68*math.sin(2*math.pi*((45+i*9)*t+65*(1-math.exp(-t*18))/18))+.22*noise*math.exp(-t*60)
        elif family=="tick":
            env=(1-math.exp(-t*1300))*math.exp(-t*(38-i*2));val=.65*math.sin(2*math.pi*(420+135*i)*t)+.24*noise
        elif family=="riser":
            env=p**(1.5+i*.08)*(1-p)**.35*2;phase+=2*math.pi*(110+200*p*p+i*55*p)/RATE;val=.28*math.sin(phase)+.15*(noise-prev)+.3*prev
        else:
            env=min(1,t*2,(duration-t)*2);base=55*2**(i/12);val=.19*math.sin(2*math.pi*base*t)+.09*math.sin(2*math.pi*base*1.5*t)+.05*math.sin(2*math.pi*base*2.01*t)+.08*prev
        fade=min(1,k/240,(n-1-k)/240)
        samples.append(max(-1,min(1,val*env*fade)))
    peak=max(.001,max(abs(x) for x in samples))
    gain=(.48 if family=="ambient" else .7)/peak
    with wave.open(str(out/f"{family}-{i+1:02d}.wav"),"wb") as w:
        w.setparams((1,2,RATE,n,"NONE","not compressed"));w.writeframes(struct.pack("<"+"h"*n,*[round(x*gain*32767) for x in samples]))
for family in ["whoosh","impact","tick","riser","ambient"]:
    for i in range(10):synth(family,i)
print("SFX",len(list(out.glob("*.wav"))))
