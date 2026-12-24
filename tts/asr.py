from faster_whisper import WhisperModel
import glob,sys
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8')
for f in sorted(glob.glob('o_*.wav')):
    s,_=m.transcribe(f,language='tr',beam_size=3); print(f,' '.join(x.text for x in s))
