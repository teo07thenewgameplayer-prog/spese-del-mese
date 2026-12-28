# Composes the background music (original, synthesised) and adds it to the videos. Usage: python3 musica.py guida piano
import sys,subprocess,os,numpy as np
SR=48000;BEAT=60/96;BAR=4*BEAT
hz=lambda m:440*2**((m-69)/12)
CH=[(41,[57,60,64,67]),(45,[55,60,64,67]),(38,[57,60,65,69]),(46,[58,62,65,69]),(41,[57,60,64,69]),(43,[58,62,65,70]),(46,[57,62,65,70]),(36,[58,60,64,67])]
def make(dur,seed=3):
    r=np.random.default_rng(seed);N=int(dur*SR);out=np.zeros((N+SR*4,2));wet=np.zeros_like(out)
    def put(t,s,g,pan=0,rev=.3):
        i=int(t*SR)
        if i>=N:return
        L=np.stack([s*np.cos((pan+1)*np.pi/4),s*np.sin((pan+1)*np.pi/4)],1)*g;j=min(len(out),i+len(L));out[i:j]+=L[:j-i];wet[i:j]+=L[:j-i]*rev
    def keys(m,d,v):   # piano elettrico morbido
        t=np.arange(int((d+1.2)*SR))/SR;f=hz(m);e=np.exp(-t*1.5)*np.minimum(1,t/.006)*np.where(t>d,np.exp(-(t-d)*7),1)
        return v*e*np.sin(2*np.pi*f*t+.9*np.exp(-t*4)*np.sin(2*np.pi*f*t)+.12*np.exp(-t*14)*np.sin(2*np.pi*f*7*t))
    def pluck(m,v):    # campanellina
        t=np.arange(int(1.4*SR))/SR;f=hz(m);return v*np.minimum(1,t/.003)*(np.exp(-t*4.5)*np.sin(2*np.pi*f*t)+.25*np.exp(-t*9)*np.sin(4*np.pi*f*t))
    def bass(m,d,v):
        t=np.arange(int((d+.15)*SR))/SR;f=hz(m);return v*np.minimum(1,t/.012)*np.exp(-t*1.1)*np.where(t>d,np.exp(-(t-d)*35),1)*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)+.08*np.sin(6*np.pi*f*t))
    def kick():
        t=np.arange(int(.28*SR))/SR;return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*30))/3))*np.exp(-t*15)*np.minimum(1,t/.002)
    def shake(v):
        n=np.diff(r.standard_normal(int(.07*SR)+2),2);t=np.arange(len(n))/SR;return v*n*np.exp(-t*60)*np.minimum(1,t/.006)
    def pad(ns,d):
        t=np.arange(int((d+1)*SR))/SR;e=np.minimum(1,t/.7)*np.clip((d+1-t)/1,0,1);return e*sum(np.sin(2*np.pi*hz(n)*t+.3*np.sin(2*np.pi*.4*t+n))+.2*np.sin(4*np.pi*hz(n)*1.002*t) for n in ns)/len(ns)
    bars=int((dur-3.6)//BAR);PAT=[0,2,1,3,2,1,3,2]
    for b in range(bars):
        t0=b*BAR;root,ns=CH[b%8];full=b>=2;fill=b%8==7
        put(t0,pad(ns,BAR),.10,0,.5)
        for q,v in((0,1),(1.5,.7),(2.5,.8)):
            for k,n in enumerate(ns):put(t0+q*BEAT+k*.007+r.uniform(0,.004),keys(n,BEAT*1.1,v),.085,(k-1.5)*.18)
        if full:
            put(t0,bass(root,BEAT*1.35,1),.20,0,0);put(t0+1.5*BEAT,bass(root,BEAT*.45,.7),.20,0,0);put(t0+2.5*BEAT,bass(root+(7 if root<43 else -5),BEAT*1.2,.8),.20,0,0)
            for q in(0,2):put(t0+q*BEAT,kick(),.20,0,0)
            for q in range(8):put(t0+(q*.5+(.04 if q%2 else 0))*BEAT,shake([.5,1][q%2]),.012,.3,.1)
        if b>=4 and (b//4)%4!=3:
            for q in range(8):
                if (q+b*3)%5!=4:put(t0+(q*.5+(.04 if q%2 else 0))*BEAT,pluck(ns[PAT[(q+b)%8]]+12,.7+.3*(q%4==0)),.055,.35*(-1)**q,.6)
    t0=bars*BAR
    for k,n in enumerate([41,53,57,60,64,67,72]):put(t0+k*.035,keys(n,3,1),.10,(k-3)*.12,.6)
    put(t0,bass(41,2.4,.8),.18,0,0);put(t0+.3,pluck(84,.8),.05,.2,.8)
    n=int(1.6*SR);t=np.arange(n)/SR;L=1<<int(np.ceil(np.log2(len(out)+n)))   # riverbero
    for c in(0,1):
        ir=np.convolve(r.standard_normal(n),np.ones(9)/9,'same')*np.exp(-t*3.6);ir/=np.sqrt((ir**2).sum());out[:,c]+=.8*np.fft.irfft(np.fft.rfft(wet[:,c],L)*np.fft.rfft(ir,L),L)[:len(out)]
    o=out[:N];f=np.ones(N);a=int(.05*SR);z=int(1.3*SR);f[:a]=np.linspace(0,1,a);f[-z:]=np.cos(np.linspace(0,np.pi/2,z))**2
    return o*f[:,None]
for v in sys.argv[1:]:
    p=f'video/{v}.mp4';d=float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',p]))
    a=make(d);a*=.7/np.abs(a).max();raw=a.astype('<f4').tobytes();I=['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-']
    m=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=raw,stderr=subprocess.PIPE).stderr.decode();l=float(m.rsplit('I:',1)[1].split()[0]);g=min(-20-l,0 if l>-20 else 20*np.log10(.85/.7)+3)
    subprocess.run(I+['-i',p,'-map','1:v','-map','0:a','-c:v','copy','-af',f'volume={g}dB,alimiter=limit=0.85:level=0','-c:a','aac','-b:a','128k','-movflags','+faststart',f'video/{v}.tmp.mp4'],input=raw,check=True);os.replace(f'video/{v}.tmp.mp4',p);print(v,'volume prima',l,'correzione',round(g,1))
