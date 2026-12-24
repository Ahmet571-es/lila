import time
from supertonic import TTS
tts=TTS(auto_download=True)
import inspect
print(inspect.signature(TTS.__init__)); print(inspect.signature(tts.synthesize)); print(tts.voice_style_names if hasattr(tts,'voice_style_names') else '')
