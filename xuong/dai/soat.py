# soat.py : soát SRT, JPG, JSON của mọi phim dài trong phim-dai/ theo giới hạn YouTube. Chạy: python3 xuong/dai/soat.py
import json,re,sys,os
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../phim-dai/'); loi=0
for n in sorted(os.listdir(R)):
    if not n.startswith('phim-') or not os.path.exists(R+n+'/seo.json'): continue
    d=json.load(open(R+n+'/seo.json')); s=open(R+n+'/phu-de.srt',encoding='utf8').read()
    t=[[int(a)*3600+int(b)*60+int(c)+int(e)/1000 for a,b,c,e in re.findall(r'(\d+):(\d+):(\d+),(\d+)',l)] for l in s.split('\n') if '-->' in l]
    im=Image.open(R+n+'/thumbnail.jpg'); L=[]; g=float(d['dai_giay'])
    if len(d['tieu_de'])>100: L.append('tiêu đề >100')
    if len(d['mo_ta'])>5000: L.append('mô tả >5000')
    the=d['the_youtube']; the=the if isinstance(the,str) else ','.join(the)
    if len(the)>500: L.append('thẻ >500 (%d)'%len(the))
    if im.size not in((1280,720),(1920,1080)) : L.append('bìa %s'%(im.size,))
    if os.path.getsize(R+n+'/thumbnail.jpg')>2e6: L.append('bìa >2MB')
    if any(b<=a for a,b in t): L.append('phụ đề ngược')
    if any(t[i+1][0]<t[i][1]-.001 for i in range(len(t)-1)): L.append('phụ đề chồng')
    if t[-1][1]>g: L.append('phụ đề dài hơn phim')
    c=d['chuong']; 
    if '0:00' not in str(c[0]) and str(c[0]).find('0')<0: L.append('chương')
    if not d['noi_dung_ai'] or d['danh_cho_tre_em']: L.append('cờ AI/trẻ em')
    if not (d['man_hinh_ket_tu_giay'] and 5<=g-float(d['man_hinh_ket_tu_giay'])<=20.05): L.append('màn kết %s'%d['man_hinh_ket_tu_giay'])
    print(n,'%d:%02d'%divmod(round(g),60),len(t),'câu','tiêu đề',len(d['tieu_de']),'thẻ',len(the),'| hết câu cuối',round(g-t[-1][1],1),'|',L or 'ổn'); loi+=len(L)
print('lỗi',loi)
