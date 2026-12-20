import subprocess, sys, numpy as np
f=sys.argv[1]; W,H=108,192
p=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True)
a=np.frombuffer(p.stdout,dtype=np.uint8).reshape(-1,H,W).astype(np.int16)
d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
n=len(a); print(f, "frames",n)
# frozen runs
fr=d<0.05; runs=[];i=0
while i<len(fr):
    if fr[i]:
        j=i
        while j<len(fr) and fr[j]: j+=1
        if j-i>=3: runs.append((round(i/30,2),j-i))
        i=j
    else: i+=1
print(" frozen runs (start s, frames>=3):",runs)
# spikes
med=np.median(d); sp=[(round((i+1)/30,2),round(float(x),1)) for i,x in enumerate(d) if x>max(12,6*med)]
print(" median diff",round(float(med),2)," spikes:",sp)
# duplicates pattern: isolated duplicate frames
dup=[round((i+1)/30,2) for i,x in enumerate(d) if x<0.05]
print(" duplicate frames total",len(dup), dup[:40])
