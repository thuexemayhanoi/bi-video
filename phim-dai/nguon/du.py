import json,collections,re,unicodedata
DM=json.load(open(__import__('pathlib').Path(__file__).resolve().parents[2]/'tai-san/danh-muc.json',encoding='utf8'))
LOAI=['Nhân vật','Con vật, sinh vật','Trang phục','Đạo cụ, đồ vật','Bối cảnh','Năng lực (skill)','Hiệu ứng hình','Động tác, máy quay','Khung hình, chữ','Tiếng động','Bài nhạc','Bộ ghép khác']
K={'N':('NV',LOAI[0]),'S':('SV',LOAI[1]),'T':('TP',LOAI[2]),'D':('DC',LOAI[3]),'B':('BC',LOAI[4]),'P':('NL',LOAI[5]),'H':('HU',LOAI[6]),'M':('BK',LOAI[7]),'G':('BK',LOAI[8]),'A':('AT',LOAI[9]),'K':('NH',LOAI[10])}
def loaikho(x):
    m,t=x['ma'],x['ten']
    if m[:2]=='NV': return LOAI[2] if ' – bộ ' in t else LOAI[0]
    if m[:2]=='SV': return LOAI[1]
    if m[:2]=='BC': return LOAI[4]
    if m[:2] in('DC','DO'): return LOAI[3]
    if m[:2]=='HU': return LOAI[6]
    if m[:2]=='BK': return LOAI[7] if t.startswith(('Động tác','Mẫu máy')) else LOAI[8] if t.startswith('Mẫu chữ') else LOAI[11]
    return LOAI[10] if t.startswith('Nhạc') else LOAI[9]
KHO={x['ma']:(x['ten'],loaikho(x)) for x in DM}
TEN={v[0]:k for k,v in KHO.items()}
BD={'me':'Mẹ','bo':'Bố','mit':'Mít, em gái Bi','ong':'Ông nội','hx':'Ông hàng xóm khó tính','tn':'Thầy Nghiêm','tt':'Bác trưởng thôn','teo':'Tèo, đứa nghịch nhất lớp','ti':'Tí, bạn thân','tuong':'Tương, chó của Bi','ba':'Bà ngoại','ca':'Bà bán cá',
'LH':'Lớp học','HL':'Hành lang trường','HT':'Hội trường trường học','ST':'Sân trường và cổng trường','TV':'Thư viện','PK':'Phòng khách nhà Bi','PN':'Phòng ngủ của Bi','BE':'Bếp và bàn ăn nhà Bi','SN':'Sân vườn nhà Bi','NB':'Nhà ông bà ở quê','QB':'Quán bún của mẹ','XM':'Tiệm sửa xe của bố','TH':'Tiệm tạp hóa và kẹo','QN':'Quán net','NX':'Nhà hàng xóm','PC':'Phố thị trấn','DL':'Đường làng','CH':'Chợ','QT':'Quảng trường','SB':'Sân bóng, sân thi đấu','RT':'Rừng và rừng tre','BS':'Bến sông và cầu gỗ','DN':'Đồi núi, vách đá','BB':'Bãi biển, làng chài','TM':'Trên mây','DR':'Đồng ruộng','TG':'Thế giới giấc mơ','AO':'Hồ và ao làng','CV':'Công viên, vườn hoa','SK':'Sân khấu hội làng','GL':'Cây đa, giếng nước, đình làng','MN':'Mái nhà phố','LT':'Làng tuyết','LB':'Lò bánh mì','PQ':'Phủ quan thời xưa','CU':'Cung vua','GA':'Ga đồ vật bị lãng quên','TAU':'Toa tàu đêm','XB':'Trong xe buýt'}
F={}
for f in('t1.txt','t2.txt','t3.txt','t4.txt'):
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l: continue
        if l[0]=='#': c=int(l[1:]); assert c not in F; F[c]={'moi':[],'lai':[TEN['Bi']]}; continue
        k,v=l.split(':',1)
        if k=='L': F[c]['lai']+=[TEN[BD[a]] for a in v.split()]
        else: F[c]['moi']+=[(k,x.strip().lstrip('!').strip(),x.strip()[0]=='!') for x in v.split(';') if x.strip()]
assert sorted(F)==list(range(1,101)),sorted(set(range(1,101))-set(F))
GOP=[]
def bo(c,dau):
    r=[t for t in F[c]['moi'] if t[1].startswith(dau) and t[0] in 'DS']; assert len(r)==1,(c,dau,r); F[c]['moi'].remove(r[0]); GOP.append((c,r[0][1])); return r[0]
for q in open('thay.txt',encoding='utf8'):
    c,d,t=q.rstrip('\n').split('|'); bo(int(c),d)
    if t!='-' and TEN[t] not in F[int(c)]['lai']: F[int(c)]['lai'].append(TEN[t])
xong={(c,x) for c,x in GOP}
for q in open('gop.txt',encoding='utf8').read().strip().split(';'):
    c,d=q.split('|')
    if any(cc==int(c) and x.startswith(d) for cc,x in xong): continue
    bo(int(c),d)
M=[l.rstrip('\n').split('|') for f in('m1.txt','m2.txt') for l in open(f,encoding='utf8')]
assert [int(m[0]) for m in M]==list(range(1,101)) and all(len(m)==17 for m in M)
CH=[]
for l in open('chung.txt',encoding='utf8'):
    k,x,p=l.rstrip('\n').split('|'); CH.append((k,x.lstrip('!'),x[0]=='!',list(range(1,101)) if p=='*' else [int(q) for q in p.split()]))
if __name__=='__main__':
    n=collections.Counter(); s=collections.defaultdict(list)
    ch=lambda t:re.sub(r'\W+',' ',t.lower()).strip()
    for c,v in F.items():
        for k,x,b in v['moi']: n[k]+=1; s[ch(x)].append(c)
    for k,x,b,p in CH: n['chung '+k]+=1; s[ch(x)].append('chung')
    print({k:v for k,v in s.items() if len(v)>1}); kk={ch(t) for t in TEN}; print('trùng kho',[k for k in s if k in kk])
    print(n,sum(n.values())); q=[len(v['moi']) for v in F.values()]; print('mỗi phim',min(q),max(q),sum(q)/100,[c for c in F if len(F[c]['moi'])<13])
    print('bắt buộc',sum(b for v in F.values() for _,_,b in v['moi'])+sum(b for _,_,b,_ in CH))
    print('không skill',[c for c in F if not any(k=='P' for k,_,_ in F[c]['moi'])])
    for m in M:
        if len(m[2])>92: print(m[0],len(m[2]),m[2])
