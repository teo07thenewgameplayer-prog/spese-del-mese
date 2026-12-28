# Gira i video della guida sull'app vera. Uso: python3 film.py guida|piano [prova]
import sys,json,subprocess,os,mimetypes,numpy as np,cv2
from playwright.sync_api import sync_playwright
NAME=sys.argv[1];TEST=len(sys.argv)>2;FPS=30;W,H,CH=1080,1920,300;Z=3
X=lambda c,k,d,n='',pay='Carta',fx=False,root='',at=1:dict(cents=c,cat=k,date=d,note=n,pay=pay,fixed=fx,at=at,up=at,root=root,day=int(d[8:]))
def store(plan=False):
    it={}
    for m in(10,11,12):
        it[f'f{m}']=X(60000,'Casa',f'2026-{m}-05','Affitto',fx=True,root='f');it[f'z{m}']=X(8240+m*90,'Spesa',f'2026-{m}-09','Supermercato',at=2);it[f'y{m}']=X(6410,'Spesa',f'2026-{m}-18','Supermercato',at=3)
        it[f'b{m}']=X(4500,'Trasporti',f'2026-{m}-12','Benzina',at=4)
        for j,d in enumerate((3,8,14,20,26)):it[f's{m}{d}']=X(600,'Sigarette',f'2026-{m}-{d:02d}','Pacchetto',pay='Contanti',at=5+j)
    s={'items':it,'wd':{'w':dict(cents=10000,date='2026-12-15',at=1,up=1)},'backup':1798441200000}
    if plan:s|={'inc':{'i':dict(cents=145000,name='Busta paga',date='2026-12-10',m='2026-12',src='p')},'pay':[{'id':'p','n':'Busta paga','cents':145000,'day':10,'from':'2026-12'}],'start':{'bank':124000,'date':'2026-12-27','at':1},'cadj':[{'cents':7000,'date':'2026-12-27'}]}
    return s
class Film:
    def __init__(s,b,st,out):
        s.b=b;x=b.new_context(viewport={'width':360,'height':540},device_scale_factor=Z,locale='it-IT',timezone_id='Europe/Rome',has_touch=True,is_mobile=True);s.p=p=x.new_page()
        def f(r):
            n=r.request.url.split('localhost/')[1] or 'index.html';q='spese-del-mese/'+n
            r.fulfill(body=open(q,'rb').read(),content_type=mimetypes.guess_type(q)[0] or 'text/plain') if os.path.isfile(q) else r.fulfill(status=404)
        x.route('http://localhost/**',f);p.on('pageerror',lambda e:print('ERR',e))
        p.add_init_script("if(!localStorage['spese-v2']){localStorage['spese-v2']=JSON.stringify(%s)}localStorage['spese-guida']='1'"%json.dumps(st))
        p.clock.set_fixed_time('2026-12-28T12:04:00+01:00');p.goto('http://localhost/');p.add_style_tag(content='*{transition:none!important;scrollbar-width:none!important;caret-color:transparent!important;-webkit-tap-highlight-color:transparent!important}::-webkit-scrollbar{display:none}#toast{display:none!important}');p.wait_for_timeout(500)
        s.c=b.new_context(viewport={'width':360,'height':640},device_scale_factor=Z).new_page();s.font=''.join(f"@font-face{{font-family:F;font-weight:{w};src:url(data:font/woff2;base64,{__import__('base64').b64encode(open(f'spese-del-mese/fonts/figtree-{w}.woff2','rb').read()).decode()})}}" for w in(400,500,600,700))
        s.img=s.shot();s.cap=None;s.pos=(180,430);s.n=0;s.keys=[]
        s.out=out;s.tmp=out.replace('.mp4','.tmp.mp4')
        s.ff=None if TEST else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','25','-profile:v','high','-g','150','-movflags','+faststart',s.tmp],stdin=subprocess.PIPE)
    dec=staticmethod(lambda b:cv2.cvtColor(cv2.imdecode(np.frombuffer(b,np.uint8),1),cv2.COLOR_BGR2RGB))
    def shot(s):return s.dec(s.p.screenshot(type='jpeg',quality=92))
    def html(s,body,h):
        s.c.set_viewport_size({'width':360,'height':h});s.c.set_content(f'<style>{s.font}*{{box-sizing:border-box}}body{{margin:0;height:{h}px;background:#141a3a;color:#fff;font:600 21px/1.25 F;overflow:hidden}}</style>'+body);s.c.evaluate('document.fonts.ready');s.c.wait_for_timeout(80);return s.dec(s.c.screenshot(type='jpeg',quality=95))
    def say(s,k,t):
        n=s.html(f'<div style="padding:15px 18px;height:100px"><div style="color:#ffd23f;font-size:14px;margin-bottom:3px">{k}</div>{t}</div>',100);assert s.c.evaluate('document.querySelector("div").scrollHeight<=100'),t
        o=s.cap;s.cap=n
        if o is not None:
            for i in range(1,7):s.frame(cap=cv2.addWeighted(n,i/6,o,1-i/6,0))
        s.keys.append(s.n)
    def frame(s,img=None,cap=None,dot=None,full=None):
        s.n+=1
        if full is not None:f=full
        else:
            f=np.empty((H,W,3),np.uint8);f[:CH]=s.cap if cap is None else cap;f[CH:]=s.img if img is None else img
            if dot:
                x,y,r,a=dot;x=int(x*Z);y=int(y*Z)+CH;R=int(r*Z)+8;y0,y1,x0,x1=max(0,y-R),min(H,y+R),max(0,x-R),min(W,x+R);o=f[y0:y1,x0:x1];q=o.copy()
                cv2.circle(q,(x-x0,y-y0),int(r*Z),(20,26,58),-1,cv2.LINE_AA);cv2.circle(q,(x-x0,y-y0),int(r*Z),(255,255,255),7,cv2.LINE_AA);f[y0:y1,x0:x1]=cv2.addWeighted(q,a,o,1-a,0)
        s.last=f
        if s.ff:s.ff.stdin.write(f.tobytes())
    def hold(s,t):
        for _ in range(1 if TEST else round(t*FPS)):s.frame()
        if TEST:s.n+=round(t*FPS)-1;s.stills.append(s.last)
    def full(s,body,t):
        im=s.html(body,640)
        for _ in range(1 if TEST else round(t*FPS)):s.frame(full=im)
        if TEST:s.n+=round(t*FPS)-1;s.stills.append(im)
        return im
    stills=[]
    def to(s,sel,do=None,quick=False,wait=.5):
        l=s.p.locator(sel).first
        b=l.bounding_box();x,y=(max(0,b['x'])+min(360,b['x']+b['width']))/2,b['y']+b['height']/2
        assert 0<=x<=360 and 0<=y<=540,(sel,b)
        a=s.pos;n=6 if quick else 15
        for i in range(1,n+1):
            k=i/n;k=k*k*(3-2*k);s.frame(dot=(a[0]+(x-a[0])*k,a[1]+(y-a[1])*k,17,.62))
        s.pos=(x,y)
        for i in range(3):s.frame(dot=(x,y,14,.85))
        if TEST:s.stills.append(s.last)
        (do or (lambda:l.tap()))();s.p.wait_for_timeout(120);o=s.img;s.img=s.shot();m=3 if quick else 7
        for i in range(1,m+1):s.frame(img=cv2.addWeighted(s.img,i/m,o,1-i/m,0),dot=(x,y,14+3*i/m,.85*(1-i/m)+.0 if not quick else .62))
        if not quick:s.hold(wait)
    def scroll(s,sel,dy,t=1.1):
        e="d=>{const e=%s;const a=e.scrollTop;e.scrollTop=a+d;const b=e.scrollTop;e.scrollTop=a;return[a,b]}"%(f"document.querySelector('{sel}')" if sel else 'document.scrollingElement')
        a,b=s.p.evaluate(e,dy);n=2 if TEST else round(t*FPS)
        for i in range(1,n+1):
            k=i/n;k=k*k*(3-2*k);s.p.evaluate("v=>{const e=%s;e.scrollTop=v}"%(f"document.querySelector('{sel}')" if sel else 'document.scrollingElement'),a+(b-a)*k);s.img=s.shot();s.frame()
        if TEST:s.n+=round(t*FPS)-2
    def swap(s):
        o=s.img;s.img=s.shot()
        for i in range(1,8):s.frame(img=cv2.addWeighted(s.img,i/7,o,1-i/7,0))
    def end(s):
        print(NAME,'durata',round(s.n/FPS,1))
        if s.ff:
            s.ff.stdin.close();assert s.ff.wait()==0;os.replace(s.tmp,s.out)
        else:
            r=s.stills;c=9;h=480;R=[cv2.resize(i,(270,h),interpolation=cv2.INTER_AREA) for i in r]
            while len(R)%c:R.append(np.full((h,270,3),255,np.uint8))
            cv2.imwrite('prova.jpg',cv2.cvtColor(np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),cv2.COLOR_RGB2BGR))
CARD=lambda big,small:f'''<div style="height:640px;display:grid;place-content:center;justify-items:center;text-align:center;padding:0 34px;background:#1f4bff"><img src="data:image/png;base64,{__import__('base64').b64encode(open('spese-del-mese/icone/icona-512.png','rb').read()).decode()}" width="132" style="border-radius:30px;box-shadow:0 0 0 3px #ffffff40"><div style="font:700 38px/1.1 F;margin-top:30px">{big}</div><div style="font:500 20px/1.35 F;margin-top:14px">{small}</div></div>'''
def guida(f):
    p=f.p
    f.poster=f.full(CARD('Spese del mese','Come si usa, in un minuto'),2.6)
    f.say('1. Segna una spesa','Tocca il + giallo.');f.hold(1.2);f.to('#plus')
    f.say('1. Segna una spesa','Scrivi quanto hai speso.');f.hold(.7)
    for c in '12,50':f.to(f'#pad [data-p="{c}"]',quick=True)
    f.hold(.6)
    f.say('1. Segna una spesa','Scegli la categoria e come hai pagato.');f.scroll('#add',220,.7);f.hold(.8)
    f.to('#cats label:has-text("Bar e ristoranti")');f.to('#pays label:has-text("Contanti")',wait=.8)
    f.say('1. Segna una spesa','Tocca «Aggiungi spesa». Fatto!');f.hold(.6);f.to('#save',wait=1)
    f.say('2. Guarda dove vanno i soldi','Nel Riepilogo c\'è il totale del mese.');f.hold(2.2)
    p.evaluate("window.T=document.querySelector('#byCat').closest('section').getBoundingClientRect().top")
    f.say('2. Guarda dove vanno i soldi','Più in basso, quanto spendi per ogni categoria.');f.scroll(None,p.evaluate('T')-14,1.6);f.hold(2.4)
    f.say('3. Correggi','Hai sbagliato? Tocca la spesa.');f.scroll(None,-(p.evaluate("scrollY-(lastB.getBoundingClientRect().top+scrollY)")+20),.8);f.hold(.8);f.to('#last .edit')
    f.say('3. Correggi','Cambia quello che serve, oppure eliminala.');f.hold(2.6);f.to('#x',wait=.2)
    f.say('4. Cerca','In Spese le trovi tutte.');f.to('[data-t=list]',wait=1.4)
    f.say('4. Cerca','Tocca una categoria: vedi quanto ci hai speso.');f.to('#byCats button:has-text("Sigarette")',wait=2.4)
    f.say('5. Contanti','Quando prelevi, segna il prelievo in Contanti.');f.to('[data-t=cash]',wait=2)
    f.say('5. Contanti','Così sai in cosa se ne vanno.');f.scroll(None,230,1.1);f.hold(2)
    f.say('6. Stipendio e saldo','Nel Profilo aggiungi lo stipendio.');f.to('[data-t=bk]',wait=.8)
    f.scroll(None,p.evaluate("incNew.getBoundingClientRect().bottom-430"),1.2);f.to('#incNew',wait=.3)
    f.p.fill('#iFrom','Stipendio');f.p.fill('#iAmt','1.450');f.p.check('#iRep');p.fill('#iDate','2026-12-10');p.evaluate('document.activeElement.blur()');f.swap()
    f.say('6. Stipendio e saldo','Ogni mese l\'app ti chiede se è arrivato.');f.hold(2.4);p.evaluate("iSave.scrollIntoView({block:'end'})");f.swap();f.to('#iSave',wait=.6)
    p.evaluate("(()=>{const b=document.querySelector('[data-y]');if(b){const c=document.querySelector('[data-g2]');}})()")
    f.say('6. Stipendio e saldo','Scrivi una volta quanto hai: poi lo aggiorna l\'app.');p.evaluate("scrollTo(0,balUp.getBoundingClientRect().bottom+scrollY-400)");f.swap();f.to('#balUp',wait=.2);p.fill('#bBank','1.240');p.fill('#bCash','57,50');p.evaluate('document.activeElement.blur()');f.swap();f.hold(1.8);f.to('#balF .main',wait=.3)
    f.say('6. Stipendio e saldo','Il Riepilogo ti dice quanto puoi spendere al giorno.');f.to('[data-t=home]',wait=3)
    f.say('7. Backup','Le spese stanno solo sul telefono: fai un backup ogni tanto.');f.to('[data-t=bk]',wait=.3);f.scroll(None,p.evaluate("bk.getBoundingClientRect().top")-14,1.2);f.hold(2.6)
    f.full(CARD('Tutto qui','Il manuale è nel Profilo,<br>sotto «Come si usa».'),3)
def piano(f):
    p=f.p
    f.poster=f.full(CARD('Piano del mese','Novità, facoltativa:<br>dividi lo stipendio prima di spenderlo'),2.8)
    p.tap('[data-t=bk]');p.evaluate("scrollTo(0,planOn.getBoundingClientRect().top+scrollY-150)");f.img=f.shot()
    f.say('Piano del mese','Nel Profilo accendi «Pianifica lo stipendio».');f.hold(1.4);f.to('.sw',wait=.9);f.to('#planGo',wait=.4)
    f.say('Piano del mese','L\'app propone quanto spendi di solito.');f.hold(1.2);f.scroll('#planD',260,1);f.hold(1.6)
    f.say('Piano del mese','Cambia le cifre: in alto vedi quanto resta libero.');i='#plL [data-c="Spesa"]'
    p.evaluate("planD.scrollTop+=document.querySelector('#plL [data-c=\"Spesa\"]').getBoundingClientRect().top-230");f.swap()
    def put():p.fill(i,'200');p.evaluate('document.activeElement.blur()')
    f.to(i,put,wait=2);f.to('#planF .main',wait=.4)
    f.say('Piano del mese','Nel Riepilogo leggi quanto ti resta per categoria.');f.to('[data-t=home]',wait=.4);f.scroll(None,p.evaluate("byCat.getBoundingClientRect().top")-60,1.4);f.hold(3)
    f.full(CARD('Non ti serve?','Lascialo spento:<br>l\'app resta com\'era.'),2.6)
with sync_playwright() as w:
    b=w.chromium.launch(args=['--lang=it-IT'],env={**os.environ,'LANG':'it_IT.UTF-8','LANGUAGE':'it'});f=Film(b,store(NAME=='piano'),f'video/{NAME}.mp4');globals()[NAME](f);f.end()
    if not TEST:cv2.imwrite(f'video/{NAME}.jpg',cv2.cvtColor(cv2.resize(f.poster,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR),[1,82])
