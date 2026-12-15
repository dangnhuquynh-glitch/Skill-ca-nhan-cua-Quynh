import sys;sys.path.insert(0,'/home/claude')
from specs.c9 import *
import mk
mk.SRC['L12']='/mnt/user-data/uploads/0a4df2bb827bbdce0f91e996a2f72d35_1.mp4'; mk.RAW['L12']='v/audio/L12raw.wav'; mk.MAP['L12']='v/L12_map.npy'
R12={'wide':[0,160,720,1280],'doc':[0,230,680,1209],'hai':[0,360,500,889],'hung':[220,340,500,889]}
HAI2=('BS Hải','Bác sĩ Chuyên khoa I')
EC12='Bình luận để bác sĩ giải đáp nhé!'
def run12(C):
    C.setdefault('R',R12);C.setdefault('endc',EC12);C.setdefault('coldzoom','wide')
    C['zooms']=[(C['main'][0][0],'wide')]  # 13/12: không zoom người nói, luôn để toàn cảnh
    run(C)
