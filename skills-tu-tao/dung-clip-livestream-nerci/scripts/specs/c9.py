import sys;sys.path.insert(0,'/home/claude');from specs.common import *
import mk
for k,f in [('L9_2','7abb81c60e6703079f890f2ae15422f3_2.mov'),('L9_3','7abb81c60e6703079f890f2ae15422f3_3.mov')]:
    mk.SRC[k]='/mnt/user-data/uploads/'+f; mk.RAW[k]=f'v/audio/{k}raw.wav'; mk.MAP[k]=f'v/{k}_map.npy'
R9={'wide':[0,160,720,1280],'doc':[40,230,640,1138]}
NB=' '
COMP=['nhẹ nhàng','sâm bổ lượng','lành mạnh','xu hướng','ăn ngọt','trái bắp','ổ bánh mì','lát bánh mì','củ khoai lang','ung thư','bỏ đói','nhịn ăn','nhịn đói','tế bào','dinh dưỡng','các chị','dự trữ','phá hủy','ưu tiên','đáp án','câu hỏi','hiểu nhầm','tưởng tượng','đúng chưa','tại sao','bình thường','quan điểm','ăn uống','giả sử','bây giờ','lý do','cơ thể','tinh bột','bánh mì','nước ngọt','nước dừa','trà sữa','sữa tươi','thốt nốt','ruột kích thích','khoai lang','chén cơm','hóa trị','xạ trị','tăng cân','tăng ký','thịt cá','thịt bò','thịt heo','thịt gà','hải sản','dầu ô liu','tác dụng','tác dụng phụ','bác sĩ','bệnh nhân','suy thận','sữa đặc','tô phở','ung thư máu','tái phát','đường huyết','ghép thận','cắt cơm','buổi tối','tế bào mỡ','giảm cân','đi khám','huyết học','suy kiệt','suy dinh dưỡng','suy mòn','tử vong','liệu pháp','điều trị','thịt đỏ','đồ nướng','gạo lứt','muối mè','vitamin D','omega 3','đóng hộp','nước ngoài','nước đường','thiếu máu','hồng cầu','vitamin B12','hiến máu','xét nghiệm','xơ gan','axit amin','ức gà','thận hư','thần y','độ lọc','uống bia','đặt ống','tĩnh mạch','nuôi cho vui','cổ tử cung','gián đoạn','dạ dày','túi mật','chạy thận','lọc máu','cặn bã','con lừa','chiếc áo','thèm ăn','nuôi ăn lại','điện giải','tiền liệt tuyến','giai đoạn','tiên lượng']
FX9=[('va lin đi dô a lô lô xin','valine, isoleucine'),('i so lô xin','isoleucine'),('lô xin','leucine'),('va lin','valine'),('a xít a min','acid amin'),('a xít','acid'),('vi ta min đê','vitamin D'),('vi ta min bê','vitamin B'),('vitamin đê','vitamin D'),('vitamin bê','vitamin B'),('vi ta min','vitamin'),('giấm bê','nhóm B'),('nhấm bê','nhóm B'),('bi xi ây','BCAA'),('lê gô','Lego'),('ô xy hoá','oxy hóa'),('ô xy hóa','oxy hóa'),('cọt tia quýt','corticoid'),('sơ gan','xơ gan'),('tập ghim','tập gym'),('he','')]+FX+[('cánh chỉ','các chị'),('cánh chị','các chị'),('cánh trị','các chị'),('tui','tôi'),('hổng','không'),('hông','không'),('dựng trữ','dự trữ'),('người.','người'),('tế tế','tế'),('kiện.','kiện'),('thuốc nốt','thốt nốt'),('xoắn quýt','sandwich'),('xăm bổ lượng','sâm bổ lượng'),('bột.','bột'),('hoặc.','hoặc'),('chút.','chút'),('với.','với'),('mà.','mà'),('đường sọc quy tôn','đường'),('số một','số 1'),('số không','số 0')]
def fx(extra=[]):
    return extra+FX9+[('unk','')]+[(c,c.replace(' ',NB)) for c in sorted(COMP,key=len,reverse=True)]
def K(*w): return [x.replace(' ',NB) if x in COMP else x for x in w]
EC='Bình luận để BS Hùng giải đáp nhé!'
def declash(C):
    sc=C.get('scenes',[])
    if not sc: return
    W=[]
    for t in C.get('tags',[]): W.append(('t',t))
    q=C.get('question')
    if q:
        for qq in ([q] if isinstance(q[0],str) else q): W.append(('q',qq))
    for k,sc_ in enumerate(sc):
        sc_=list(sc_);a0,b0=sc_[1],sc_[2]
        for kind,w in W:
            wa,wb=w[-2],w[-1]
            if a0<wb and b0>wa:
                if kind=='t' and a0-0.3-wa>=2.5:
                    i=C['tags'].index(w);nt=list(w);nt[-1]=round(a0-0.3,2);C['tags'][i]=tuple(nt);W=[(kk,(tuple(nt) if ww is w else ww)) for kk,ww in W]
                else:
                    a0=round(wb+0.25,2)
        if a0>=b0-1.0: print('WARN declash',C['id'],sc_[1],a0,b0)
        sc_[1]=a0;sc[k]=tuple(sc_)
def run(C):
    declash(C)
    C.setdefault('pill',PU);C.setdefault('R',R9);C.setdefault('panel',BOT);C.setdefault('outro',1);C.setdefault('rebase',1);C.setdefault('coldzoom','wide');C.setdefault('endc',EC)
    if sys.argv[1]=='build':
        d,T=mk.build(C)
        for s in T['subs']: print(round(s['a'],1),s['text'])
    else: print(mk.render(C,sys.argv[2] if len(sys.argv)>2 else None))
