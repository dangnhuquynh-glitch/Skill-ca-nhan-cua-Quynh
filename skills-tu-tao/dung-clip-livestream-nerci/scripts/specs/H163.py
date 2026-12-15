import sys;sys.path.insert(0,"/home/claude")
from specs.c12 import *
C=dict(id='h163',src='L12',wfiles=['L12_260','L12_2082','L12_2164'],out='HAI_163_Keo_ngu_melatonin_magie_co_nen_dung.mp4',pill=PH,
 cold=(2140.55,2145.5),main=[(264.25,275.5),(2090.1,2102.4),(2109.1,2117.7),(2118.0,2129.55),(2140.55,2145.5),(2167.25,2197.7)],
 fixes=fx([('may nhê','magie'),('ma nhê','magie'),('ông','ông'),('ong','ông'),('chút đỉnh','chút đỉnh'),('carbon iran','carbohydrate'),('omega ba','omega 3'),('vitamin d','vitamin D'),('cpti','CBT-I'),('mất ngủ mạng','mất ngủ mạn'),('cái cái cái','cái'),('dạng kẹo ngủ hoặc','dạng kẹo ngủ hoặc'),('chúng ta','chúng ta'),('rồi.','rồi'),('đó.','đó'),('á.',''),('á',''),('há',''),('nè',''),('này',''),('thì thật cái','thì thật ra cái')]),
 kw=K('magie','thiếu','không có tác dụng','tinh bột','chất béo','omega 3','sắt','vitamin D','kẽm','melatonin','kẹo ngủ','tác dụng nhanh','mất ngủ mạn','CBT-I','hàng đầu','bằng chứng','hạn chế'),
 big=('KẸO NGỦ MELATONIN','CÓ NÊN DÙNG?'),
 tags=[('L',*HAI2,264.3,268.7)],zooms=[(264.25,'hai')],
 scenes=[('steps',264.25,275.5,dict(title='UỐNG MAGIE ĐỂ NGỦ',steps=[['Thiếu: cải thiện chút đỉnh',269.1,Y],['Không thiếu: không có tác dụng',272.1,R]])),
  ('steps',2090.1,2117.7,dict(title='ẢNH HƯỞNG GIẤC NGỦ',steps=[['Cắt tinh bột hoặc ăn quá nhiều',2090.1],['Sắt, vitamin D, kẽm',2112.4,Y]])),
  ('steps',2118.0,2145.6,dict(title='KẸO NGỦ MELATONIN',steps=[['Thường là loại tác dụng nhanh',2126.6],['Mất ngủ mạn: không dùng melatonin',2140.6,R]])),
  ('steps',2167.25,2197.7,dict(title='ƯU TIÊN TRƯỚC',steps=[['Liệu pháp tâm lý CBT-I',2167.3,G],['Được công nhận, nhiều nghiên cứu',2186.9,G],['Magie: bằng chứng còn hạn chế',2189.8,Y]]))],
 endq='Bạn đã từng dùng kẹo ngủ chưa?')
run12(C)
