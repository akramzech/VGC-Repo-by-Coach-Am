# Adunan bunyi filem: suara + skor + ambien + foley. Isyarat dalam bunyi.py, masa babak dalam projek.json. guna: python3 adun.py
import json,subprocess,array,math,os,sys,re
from concurrent.futures import ThreadPoolExecutor as TP
os.chdir(os.path.dirname(os.path.abspath(__file__))); M=json.load(open('projek.json')); T=M['total']; B={b['id']:b for b in M['beats']}; A='audio/'
run=lambda c:subprocess.run(c,check=True)
def N(f):
    L=[A+d+f+e for d in('sfx/','muzik/','stem/_') for e in('.mp3','.wav')]; return next((p for p in L if os.path.exists(p)),None)
def pcm(f,ss=0,d=None,sr=24000):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',f,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout; return array.array('h',p[:len(p)//2*2])
def lev(e):
    a=pcm(N(e[1]),e[2],e[3])
    if not a: sys.exit(f'{e[1]}: tiada bunyi pada saat {e[2]} (fail lebih pendek?)')
    return 20*math.log10(max(1e-6,math.sqrt(sum(x*x for x in a)/len(a))/32768)),20*math.log10(max(1,max(map(abs,a)))/32768)
dur=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
E=[]  # bas,fail,mula-sumber,tempoh,mula-video,aras,mod(r=rms,p=puncak),masuk,keluar,penapis
def mu(f,ss,d,at,l,fi=.05,fo=.4,x=''): E.append(('mz',f,ss,d,at,l+4,'r',fi,fo,x))
def am(f,ss,at,to,l,fi=.12,fo=.12,x=''): E.append(('am',f,ss,to-at,at,l+3,'r',fi,fo,x))
def fx(f,at,l,ss=0,d=9,fi=.004,fo=.08,x=''): E.append(('fx',f,ss,d,at,l,'p',fi,fo,x))
lp=lambda h:f'lowpass=f={h}'; pit=lambda k:f'asetrate=44100*{k:.4f},aresample=48000'
os.makedirs(A+'stem',exist_ok=True)
# bunyi ganti ringkas, dijana hanya kalau projek tiada fail sebenar dengan nama itu dalam audio/sfx/
SIN={'pop':"aevalsrc='.8*sin(2*PI*(420*t+1500*t*t))*exp(-26*t)':d=0.25:s=48000",
 'thud':"aevalsrc='.9*sin(2*PI*(38*t+9*(1-exp(-14*t))))*exp(-7*t)':d=0.8:s=48000",
 'titik':"aevalsrc='.7*sin(2*PI*(900*t-900*t*t))*exp(-34*t)':d=0.2:s=48000",
 'hit':"aevalsrc='.8*sin(2*PI*(34*t+7*(1-exp(-18*t))))*exp(-2.6*t)+.5*(random(0)-.5)*exp(-30*t)':d=1.8:s=48000,lowpass=f=3200",
 'braam':"aevalsrc='(sin(2*PI*55*t)+.6*sin(2*PI*82.5*t)+.4*sin(2*PI*110.6*t)+.3*sin(2*PI*165*t))*.4*(1-exp(-9*t))*exp(-1.1*t)':d=3:s=48000,lowpass=f=900",
 'riser':"aevalsrc='(.35*sin(2*PI*(90*t+55*t*t))+.5*(random(0)-.5))*pow(t/2.8,2.2)':d=2.8:s=48000,highpass=f=120",
 'lalu':"aevalsrc='(random(0)-.5)*pow(sin(PI*t/1.4),3)':d=1.4:s=48000,bandpass=f=700:t=h:w=900",
 'kocak':"aevalsrc='(random(0)-.5)*(1-exp(-60*t))*exp(-5*t)':d=1.2:s=48000,highpass=f=500,lowpass=f=5200",
 'jantung':"aevalsrc='sin(2*PI*48*t)*(exp(-16*mod(t,1))+.7*gte(mod(t,1),.28)*exp(-18*(mod(t,1)-.28)))*.8':d=30:s=48000,lowpass=f=160",
 'ombak':"anoisesrc=c=pink:r=48000:d=60:a=.6:seed=7,lowpass=f=1800,tremolo=f=0.13:d=0.7",
 'dalam':"anoisesrc=c=brown:r=48000:d=60:a=.8:seed=9,lowpass=f=260",
 'angin':"anoisesrc=c=pink:r=48000:d=60:a=.6:seed=5,bandpass=f=420:t=h:w=380,tremolo=f=0.11:d=0.6"}
_t=open('bunyi.py',encoding='utf-8').read(); G=[]
for n,s in SIN.items():
    if N(n) and not N(n).startswith(A+'stem/_'): continue
    if n not in('pop','thud') and not re.search(rf"^[^#]*['\"]{n}['\"]",_t,re.M): continue
    if n not in('pop','thud'): G.append(n)
    if not N(n): run(['ffmpeg','-v','error','-y','-f','lavfi','-i',s,f'{A}stem/_{n}.wav'])
if G: print('bunyi ganti (dijana, bukan rakaman):',', '.join(G))
exec(compile(_t,'bunyi.py','exec'))
for b in M['beats']:
    L=b.get('label')
    if L:
        t=b['t0']+L['masa']; g=L['jenis']=='hijau'; fx('pop',t,-15,x=pit(1.15 if g else .8))
        if not g: fx('thud',t+.02,-17,0,.7,fo=.45)
tiada=sorted({e[1] for e in E if not N(e[1])})
if tiada: sys.exit('TIADA FAIL BUNYI: '+', '.join(tiada))
for e in E:
    if not(0<=e[4]<T): sys.exit(f'{e[1]} pada {e[4]}s di luar video ({T}s)')
E=[(b,f,ss,min(d,dur(N(f))-ss,T-at),at,l,m,fi,fo,x) for b,f,ss,d,at,l,m,fi,fo,x in E]
with TP(6) as ex: LV=list(ex.map(lev,E))
st=lambda b:A+'stem/'+b+'.wav'
def bas(b):
    inp=[];g=[];k=0
    for e,(r,p) in zip(E,LV):
        if e[0]!=b: continue
        _,f,ss,d,at,l,m,fi,fo,x=e; v=l-(r if m=='r' else p)
        if v>30: print('AWAS gain tinggi',f,round(v),'dB: fail ini senyap pada bahagian itu')
        inp+=['-ss',str(ss),'-t',f'{d:.3f}','-i',N(f)]
        g.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d={fi},afade=t=out:st={max(0,d-fo):.3f}:d={fo}{','+x if x else ''},aresample=48000,volume={v:.2f}dB,adelay={int(at*48000)}S:all=1[s{k}]"); k+=1
    # anullsrc sebagai input pertama: setiap stem mesti sepanjang video, kalau tidak lapisan hujung hilang masa sidechain
    g.append(f"anullsrc=r=48000:cl=stereo:d={T}[nol];[nol]"+''.join(f'[s{i}]' for i in range(k))+f"amix={k+1}:normalize=0:duration=first[o]")
    run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(g),'-map','[o]','-c:a','pcm_f32le',st(b)])
def suara():
    v=M['vo']; f=v['fail']; nol=f"anullsrc=r=48000:cl=stereo:d={T}"
    if not os.path.exists(f): print('AWAS tiada suara',f,'(stem kosong)'); return run(['ffmpeg','-v','error','-y','-f','lavfi','-i',nol,'-c:a','pcm_f32le',st('vo')])
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]); db=v.get('db','auto'); db=round(-15.7-I,2) if db=='auto' else db
    # suara: gain sahaja, tiada EQ/kompres. jeda = senyap yang disisip; naik = baris yang rakamannya terlalu lembut
    ch=f'volume={db}dB'+''.join(f",volume='if(between(t,{n['dari']},{n['ke']}),{10**(n['db']/20):.3f},1)':eval=frame" for n in v.get('naik',[]))
    J=sorted(v.get('jeda',[]),key=lambda j:j['pada']); cut=[0]+[j['pada'] for j in J]+[None]; k=len(J)+1; off=v['lead']; g=[f"{nol}[nol]",f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,{ch},asplit={k}"+''.join(f'[p{i}]' for i in range(k))]
    for i in range(k):
        if i: off+=J[i-1]['saat']
        g.append(f"[p{i}]atrim=start={cut[i]}"+(f":end={cut[i+1]}" if cut[i+1] else '')+f",asetpts=PTS-STARTPTS,adelay={round((off+cut[i])*1000)}:all=1[q{i}]")
    g.append('[nol]'+''.join(f'[q{i}]' for i in range(k))+f'amix={k+1}:normalize=0:duration=first[o]')
    h=off+dur(f)
    if h>T: print(f'AWAS suara tamat pada {h:.2f}s, lebih panjang dari video {T}s')
    run(['ffmpeg','-v','error','-y','-i',f,'-filter_complex',';'.join(g),'-map','[o]','-c:a','pcm_f32le',st('vo')]); print(f'suara {I} LUFS, gain {db} dB')
with TP(4) as ex: [f.result() for f in [ex.submit(suara)]+[ex.submit(bas,b) for b in('mz','am','fx')]]
G="[0:a]asplit=3[vo][k1][k2];[1:a][k1]sidechaincompress=threshold=.035:ratio=1.7:attack=80:release=450:knee=6[a];[2:a][k2]sidechaincompress=threshold=.05:ratio=1.4:attack=80:release=350[b];[vo][a][b][3:a]amix=4:normalize=0:duration=first,alimiter=limit=0.80:attack=4:release=70:level=0,"+f"afade=t=out:st={T-.35:.3f}:d=0.35[m]"
run(['ffmpeg','-v','error','-y']+sum([['-i',st(b)] for b in('vo','mz','am','fx')],[])+['-filter_complex',G,'-map','[m]','-ar','48000','-c:a','pcm_s24le',A+'adunan.wav']); print(len(E),'lapisan bunyi -> audio/adunan.wav')
