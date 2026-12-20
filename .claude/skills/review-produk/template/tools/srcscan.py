import subprocess, sys, numpy as np
f=sys.argv[1]; W,H=72,128
p=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-vf",f"fps=30,scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True)
a=np.frombuffer(p.stdout,dtype=np.uint8).reshape(-1,H,W).astype(np.int16)
d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
print(f.split("/")[-1],len(a))
print([(round((i+1)/30,2),round(float(x),1)) for i,x in enumerate(d) if x>20])
