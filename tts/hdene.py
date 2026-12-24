import json,numpy as np,soundfile as sf,sys,random
from asrlib import dinle
H=list(json.load(open('heceler.json'))); random.seed(int(sys.argv[1])); L=random.sample([h for h in H if len(h)==3],16); sr=44100
x=np.concatenate([np.concatenate([sf.read(f'hece/{h}.wav')[0],np.zeros(int(.7*sr))]) for h in L]); print(' '.join(L)); print(dinle(x,sr,prompt='Türkçe heceler: kal, ser, mut, tık, bon, zil, gör, düş.')); print(dinle(x,sr))
