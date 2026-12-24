import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
_m=None
def model():
    global _m
    if _m is None: _m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
    return _m
def dinle(x,sr,prompt=None,beam=2):
    from math import gcd
    g=gcd(sr,16000); y=resample_poly(x,16000//g,sr//g).astype(np.float32)
    s,_=model().transcribe(y,language='tr',beam_size=beam,initial_prompt=prompt,condition_on_previous_text=False,without_timestamps=True)
    return ' '.join(t.text.strip() for t in s)
