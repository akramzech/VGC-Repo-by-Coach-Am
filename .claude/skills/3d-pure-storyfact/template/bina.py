#!/usr/bin/env python3
"""Satu arahan untuk setiap langkah. Jalankan dari mana-mana: python3 <projek>/bina.py <langkah>
  semak-alat                 node, ffmpeg, three, chrome, whisper ada atau tidak
  lihat "1:t=.5,1.2" "2:n=4" still cepat pada saat tertentu atau n titik -> semak/lihat.jpg, saiz penuh dalam semak/penuh/
  papan [id ...]             storyboard semua babak (atau id yang diubah sahaja) -> papan/
  transkrip FAIL.mp3         masa setiap perkataan
  dengar FAIL.mp3            sampul kenyaringan, untuk cari di mana hentaman dalam fail bunyi
  gerak [id ...]             6 titik setiap babak dalam satu helaian -> semak/gerak-*.jpg
  klip [id ...]              render klip 1080x1920
  bunyi                      adun audio dan cetak aras setiap saat
  preview N                  klip + audio -> <slug>_preview_vN.mp4 dan salinan telefon
  final N                    versi akhir dari klip dan audio yang sama, dibanding dengan preview vN
  semak FAIL.mp4             durasi, frame, hitam, beku, kenyaringan, transkrip, helaian gambar"""
import json,os,sys,subprocess,glob,re,html,tempfile,shutil,math
from concurrent.futures import ThreadPoolExecutor as TP
from pathlib import Path
if os.name=='nt' and not sys.flags.utf8_mode: sys.exit(subprocess.run([sys.executable,'-X','utf8',*sys.argv]).returncode)
D=os.path.dirname(os.path.abspath(__file__)); CW=os.getcwd(); os.chdir(D); M=json.load(open('projek.json')); BB=M['beats']; IDS=[b['id'] for b in BB]; FPS=M['fps']; T=M['total']; C,a=(sys.argv[1] if len(sys.argv)>1 else ''),sys.argv[2:]
def out(c): r=subprocess.run(c,capture_output=True,text=True); return r.stdout+r.stderr
def run(c):
    if subprocess.run(c).returncode: sys.exit('GAGAL: '+' '.join(map(str,c))[:300])
nf=lambda b:round(b['t1']*FPS)-round(b['t0']*FPS)
def fail(p): return p if os.path.isabs(p) else next((q for q in(os.path.join(CW,p),os.path.join(D,p)) if os.path.exists(q)),p)
def sah():
    e=[]; t=0
    for b in BB:
        if abs(b['t0']-t)>1e-6: e.append(f"babak {b['id']} mula {b['t0']}, sepatutnya {t}")
        t=b['t1']; L=b.get('label')
        if b['t1']<=b['t0']: e.append(f"babak {b['id']} tempoh tidak sah")
        if L and not 0<=L['masa']<b['t1']-b['t0']: e.append(f"label {b['id']} di luar babak")
    if abs(t-T)>1e-6: e.append(f'babak akhir tamat {t}, total {T}')
    if len(set(IDS))<len(IDS): e.append('id babak berulang')
    if e: sys.exit('projek.json:\n  '+'\n  '.join(e))
def node(mode,o,jobs): run(['node','render.mjs',mode,o]+jobs)
def helai(files,o,w,cols): 
    d=tempfile.mkdtemp(); [shutil.copy(f,f'{d}/{i:04d}.jpg') for i,f in enumerate(files)]; r=math.ceil(len(files)/cols); run(['ffmpeg','-v','error','-y','-i',d+'/%04d.jpg','-vf',f'scale={w}:-1,tile={cols}x{r}:padding=6','-frames:v','1','-q:v','3',o]); shutil.rmtree(d); print(o)
def chrome():
    if os.environ.get('CHROME_SHELL'): return os.environ['CHROME_SHELL']
    L=[p.replace('\\','/') for c in('hyperframes/chrome','puppeteer') for e in('','.exe') for p in glob.glob(os.path.expanduser(f'~/.cache/{c}/chrome-headless-shell/*/*/chrome-headless-shell{e}'))]
    return max(L,key=lambda p:[int(x) for x in re.findall(r'\d+',p.split('chrome-headless-shell/')[1].split('/')[0])][-4:]) if L else None
def whisper(): 
    m=os.environ.get('WHISPER_MODEL') or next(iter(glob.glob(os.path.expanduser('~/.cache/hyperframes/whisper/models/ggml-medium.bin'))+glob.glob(os.path.expanduser('~/.cache/hyperframes/whisper/models/ggml-*.bin'))),None); return m if m and shutil.which('whisper-cli') else None
def fw():
    import importlib.util; return importlib.util.find_spec('faster_whisper') is not None
def tulis(f,*x):
    m=whisper()
    if not m:
        if not fw(): return 'TIADA pentranskrip: jalankan bash setup.sh, atau semak ayat dengan telinga'
        from faster_whisper import WhisperModel
        hub=os.path.expanduser('~/.cache/huggingface/hub/models--Systran--faster-whisper-'); n=os.environ.get('MODEL') or next((k for k in('large-v3','medium') if os.path.exists(hub+k)),'medium')
        if not os.path.exists(hub+n): print(f'muat turun model whisper {n} (sekali sahaja)...',flush=True)
        L=list(WhisperModel(n,device='cpu',compute_type='int8').transcribe(f,language='ms',word_timestamps=True)[0])
        return ' '.join(s.text.strip() for s in L) if '-nt' in x else '\n'.join(f'{w.start:7.2f} {w.end:7.2f}  {w.word.strip()}' for s in L for w in s.words)
    w=tempfile.mktemp('.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','16000','-ac','1',w]); r=subprocess.run(['whisper-cli','-m',m,'-l','ms','-f',w,*x],capture_output=True,text=True).stdout; os.remove(w); return r
def senarai(ids):
    x=[i for i in ids if i not in IDS]
    if x: sys.exit('id tiada: '+' '.join(x))
    return ids or IDS
def papan(ids):
    os.makedirs('papan/frames',exist_ok=True); V=M.get('versi',1); full=not ids; jobs=[]
    for b in BB:
        if b['id'] in senarai(ids): L=b.get('label'); d=b['t1']-b['t0']; jobs.append((b['id'],b.get('papan',min(d-.05,(L['masa']+.7) if L else d*.55))))
    t=tempfile.mkdtemp(); node('still',t,[f'{i}:t={s:.2f}' for i,s in jobs])
    for i,_ in jobs: shutil.move(glob.glob(f'{t}/{glob.escape(i)}_*.jpg')[0],f'papan/frames/{i}.jpg')
    css="<meta charset=utf8><style>@font-face{font-family:I;src:url(../src/inter-900.woff2)}*{margin:0;box-sizing:border-box}body{background:#10181d;color:#eef3f4;font-family:-apple-system,'Helvetica Neue',sans-serif;padding:44px}h1{font:900 40px I;margin-bottom:6px}.s{color:#9fb0b8;font-size:21px;margin-bottom:26px}.g{display:grid;gap:24px;grid-template-columns:repeat(4,1fr)}img{width:100%;display:block;border-radius:10px}.n{font:900 25px I;margin:12px 0 5px}.n span{color:#8fd0de;font:500 18px 'Helvetica Neue',sans-serif;margin-left:8px}.l{font-size:19px;line-height:1.36}.v{font-size:16.5px;line-height:1.35;color:#9fb0b8;margin-top:6px}.d img{outline:6px solid #ffd21f}.d .n:after{content:'DIUBAH';background:#ffd21f;color:#111;font-size:15px;padding:3px 8px;border-radius:5px;margin-left:8px}</style>"
    h=html.escape; pg=math.ceil(len(BB)/8)
    for p in range(pg):
        q=BB[p*8:p*8+8]; body=f"<h1>{h(M['tajuk'].upper())} · storyboard v{V}</h1><div class=s>Halaman {p+1}/{pg} · 3D sebenar (Three.js) · {T:.0f} saat</div><div class=g>"+''.join(f"<div class='{'d' if not full and b['id'] in ids else ''}'><img src='frames/{b['id']}.jpg'><div class=n>{h(b['id'].upper())}<span>{b['t0']:.1f}s</span></div><div class=l>{h(b.get('ayat',''))}</div><div class=v>{h(b.get('visual',''))}</div></div>" for b in q)+'</div>'
        open('papan/_.html','w').write(css+body); o=f'papan/storyboard_v{V}_p{p+1}'; u=tempfile.mkdtemp()
        subprocess.run([chrome(),'--headless','--allow-file-access-from-files','--hide-scrollbars','--user-data-dir='+u,f'--window-size=1880,{190+965*math.ceil(len(q)/4)}','--virtual-time-budget=6000','--screenshot='+os.path.abspath(o+'.png'),Path('papan/_.html').resolve().as_uri()],capture_output=True); run(['ffmpeg','-v','error','-y','-i',o+'.png','-q:v','2',o+'.jpg']); os.remove(o+'.png'); os.remove('papan/_.html'); shutil.rmtree(u,True); print(o+'.jpg')
def cantum(o,crf,preset,ab):
    for b in BB:
        f=f"klip/{b['id']}.mp4"
        if not os.path.exists(f): sys.exit('tiada '+f+' : jalankan klip '+b['id'])
        n=int(out(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]).strip().split(',')[0] or 0)
        if n!=nf(b): sys.exit(f"{f}: {n} frame, sepatutnya {nf(b)}. Masa berubah? Render semula babak itu.")
    t=tempfile.mktemp('.txt'); open(t,'w').write(''.join("file '"+os.path.abspath(f"klip/{i}.mp4").replace('\\','/').replace("'","'\\''")+"'\n" for i in IDS))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',t,'-i','audio/adunan.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset',preset,'-crf',str(crf),'-pix_fmt','yuv420p','-r',str(FPS),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a',ab,'-movflags','+faststart',o]); os.remove(t)
def semak(f):
    os.makedirs('semak',exist_ok=True); s=f"semak/{os.path.basename(f)[:-4]}.jpg"; k=min(40,max(5,math.ceil(T/5)*5)); n=T/k
    J=[lambda:out(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_name,width,height,nb_frames','-of','default=nw=1',f]).replace('\n',' '),
     lambda:'hitam/beku: '+(' '.join(re.findall(r'black_start:\S+ black_end:\S+|freeze_\w+: [\d.]+',out(['ffmpeg','-hide_banner','-i',f,'-vf','blackdetect=d=0.05:pix_th=0.05,freezedetect=n=0.0003:d=0.4','-an','-f','null','-']))) or 'tiada'),
     lambda:' '.join(re.findall(r'(?:I|LRA|Peak):\s+\S+ \S+',out(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-vn','-f','null','-']))[-3:]),
     lambda:'TRANSKRIP: '+(' '.join(tulis(f,'-nt').split()) if os.path.exists(M['vo']['fail']) else 'tiada suara lagi, dilangkau'),
     lambda:out(['ffmpeg','-v','error','-y','-i',f,'-vf',f'fps=1/{n},scale=216:-1,tile={min(10,k)}x{math.ceil(k/10)}','-frames:v','1',s]) or s]
    with TP(5) as ex: print('\n'.join(ex.map(lambda j:j(),J)))
    print('SKRIP:     '+' '.join(b.get('ayat','') for b in BB)); w=round(T*FPS); print(f'sasaran: {T}s, {w} frame, 1080x1920, sekitar -15 LUFS, puncak bawah -1 dBFS')
def sampul(f,w):
    import array; p=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','12000','-f','s16le','-'],capture_output=True).stdout; x=array.array('h',p[:len(p)//2*2]); k=int(12000*w); return [20*math.log10(max(1,math.sqrt(sum(v*v for v in x[i:i+k])/len(x[i:i+k])))/32768) for i in range(0,len(x),k)]
if C=='semak-alat':
    r=subprocess.run(['node','render.mjs','alat','semak'],capture_output=True,text=True); print('three/esbuild + chrome:','ok' if r.returncode==0 else (r.stdout+r.stderr).strip())
    for x in('ffmpeg','ffprobe'): print(x+':',shutil.which(x) or 'TIADA')
    print('transkrip:','whisper-cli' if whisper() else 'faster-whisper' if fw() else 'TIADA (bash setup.sh)')
elif C=='transkrip': print(tulis(fail(a[0]),'-ml','1','-sow'))
elif C=='dengar':
    for f in a: f=fail(f); d=float(out(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); w=.125 if d<=12 else .5; print(f'{os.path.basename(f)} {d:.2f}s, setiap {w}s:',' '.join(f'{x:.0f}' for x in sampul(f,w)[:160]))
elif C in('lihat','papan','gerak','klip','bunyi','preview','final','semak'):
    sah(); os.makedirs('semak',exist_ok=True)
    if C=='lihat': t=tempfile.mkdtemp(); node('still',t,a); L=sorted(glob.glob(t+'/*.jpg')); shutil.rmtree('semak/penuh',True); shutil.copytree(t,'semak/penuh'); helai(L,'semak/lihat.jpg',540 if len(L)<4 else 360,min(6,len(L))); shutil.rmtree(t)
    elif C=='papan': papan(a)
    elif C=='gerak':
        for i in senarai(a): pass
        t=tempfile.mkdtemp(); I=senarai(a); node('still',t,[i+':n=6' for i in I])
        for k in range(0,len(I),4): helai(sum([sorted(glob.glob(f'{t}/{glob.escape(i)}_*.jpg')) for i in I[k:k+4]],[]),f'semak/gerak-{k//4+1}.jpg',300,6)
        shutil.rmtree(t)
    elif C=='klip': node('video',os.path.abspath('klip'),senarai(a))
    elif C=='bunyi':
        run([sys.executable,'adun.py']); E={k:sampul(f'audio/stem/{k}.wav' if k!='mix' else 'audio/adunan.wav',1) for k in('mix','vo','mz','am','fx')}; print('saat  '+' '.join(f'{k:>4}' for k in E))
        for i in range(len(E['mix'])): 
            L=[E[k][i] if i<len(E[k]) else -90 for k in E]; print(f'{i:>4}  '+' '.join(f'{x:4.0f}' for x in L)+('  <- latar lebih kuat dari suara' if L[1]>-26 and max(L[2:])>L[1] else ''))
    elif C=='preview':
        o=f"{M['slug']}_preview_v{a[0] if a else 1}.mp4"; cantum(o,18,'medium','256k'); k=min(2600,int(27*8192/T)-180); run(['ffmpeg','-v','error','-y','-i',o,'-c:v','libx264','-preset','fast','-crf','23','-maxrate',f'{k}k','-bufsize',f'{2*k}k','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-movflags','+faststart',o[:-4]+'_telefon.mp4']); print(o,o[:-4]+'_telefon.mp4'); semak(o)
    elif C=='final':
        p=f"{M['slug']}_preview_v{a[0] if a else 1}.mp4"; o=f"{M['slug']}_FINAL.mp4"
        if not os.path.exists(p): sys.exit('tiada '+p)
        if any(os.path.getmtime(x)>os.path.getmtime(p) for x in[f'klip/{i}.mp4' for i in IDS]+['audio/adunan.wav']): sys.exit('Klip atau adunan berubah selepas preview itu. Buat preview baru dan minta kelulusan dulu.')
        cantum(o,15,'medium','320k'); print('sama dengan preview (SSIM):',*re.findall(r'All:([\d.]+)',out(['ffmpeg','-hide_banner','-i',o,'-i',p,'-filter_complex','[0:v]scale=540:-1[a];[1:v]scale=540:-1[b];[a][b]ssim','-an','-f','null','-']))[-1:]); semak(o)
    elif C=='semak': semak(fail(a[0]))
else: print(__doc__)
