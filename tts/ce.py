import soundfile as sf
from kontrol import *
for t,ms in [('cami',['Cami!','Camii.','Câmi.','cami','Camı.','Cam mi.']),('seccade',['Secade.','Sejade.','Secccade.','Sedcade.','Sec cade.','Sec-cade.'])]:
    for m in ms:
        for hz in (.85,.75):
            x=soyle(m,'F2',14,hz); print(t,m,hz,dinle(x,sr),flush=True)
