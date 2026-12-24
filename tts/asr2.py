import glob,soundfile as sf,time
from asrlib import dinle
for f in sorted(glob.glob('o_*.wav')):
    x,sr=sf.read(f); t=time.time(); print(f,dinle(x,sr),round(time.time()-t,1),flush=True)
