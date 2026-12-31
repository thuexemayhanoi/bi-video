import collections,math,json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.pagebreak import Break
from openpyxl.utils import get_column_letter as CL
from du import *
NHOM={'A':'Siêu năng lực cơ thể','B':'Siêu anh hùng kiểu bom tấn','C':'Thầy đỉnh cao dạy Bi','D':'Võ công, kiếm hiệp','E':'Phép thuật','F':'Quái vật và bạn lạ','G':'Robot, máy móc, nhân bản','H':'Thời gian và đa vũ trụ','I':'Vũ trụ và trò chơi','K':'Thần thoại và đổi thân'}
I={int(m[0]):m for m in M}; assert all(len(m[2])<=100 for m in M) and all(12<=int(m[11])<=20 for m in M)
# --- 10 lô, mỗi lô đủ 10 nhóm; phim chủ kênh gợi ý và phim điểm cao làm trước
uu=[12,51,21,1,61,93,72,31,2,11,91]; TK={'C':2,'V':1,'T':0}
hang={}
for g in NHOM:
    ds=sorted((n for n in I if I[n][1]==g),key=lambda n:(uu.index(n) if n in uu else 99,-(int(I[n][12])+int(I[n][13])+TK[I[n][14]]),n))
    assert len(ds)==10
    for i,n in enumerate(ds): hang[n]=i+1
lo=hang
def xep(ds,truoc):      # không 3 kết cùng kiểu liền nhau, phim điểm cao lên trước
    kq=[]; con=sorted(ds,key=lambda n:(-(int(I[n][12])+int(I[n][13])+TK[I[n][14]]),n)); nho=list(truoc)
    while con:
        for n in con:
            if not(len(nho)>=2 and nho[-1]==nho[-2]==I[n][10]): break
        kq.append(n); con.remove(n); nho.append(I[n][10])
    return kq,nho[-2:]
thutu={}; cuoi=[]
import itertools
for l in range(1,11):
    ds=[n for n in I if lo[n]==l]; best=None
    # rải kết "Ấm" cho đều: xen kẽ Ấm và kết khác
    am=sorted([n for n in ds if I[n][10]=='Ấm'],key=lambda n:-(int(I[n][12])+int(I[n][13]))); kh=sorted([n for n in ds if I[n][10]!='Ấm'],key=lambda n:-(int(I[n][12])+int(I[n][13])))
    kq=[]; nho=list(cuoi)
    while am or kh:
        ha=len(nho)>=2 and nho[-1]==nho[-2]=='Ấm'
        chon=kh if kh and (ha or not am or len(am)<=2*len(kh)-2 and nho[-1:]==['Ấm']) else am or kh
        n=chon.pop(0); kq.append(n); nho.append(I[n][10])
    cuoi=nho[-2:]
    for n in kq: thutu[n]=len(thutu)+1
seq=[I[n][10] for n in sorted(thutu,key=thutu.get)]
run=max(len(list(g)) for _,g in itertools.groupby(seq)); print('chuỗi kết giống nhau dài nhất',run)
# --- danh sách món mới
sau=collections.Counter()
for m in KHO: sau[m[:2]]=max(sau[m[:2]],int(m[2:]))
rows=[]
def add(k,x,b,p,dung,d):
    pre,t=K[k]; sau[pre]+=1; rows.append([f'{pre}{sau[pre]:03d}',x[0].upper()+x[1:],t,p,dung,'Bắt buộc' if b else 'Đa dạng',d,'Chưa dựng'])
for l in range(1,11):
    for k,x,b,p in CH:
        if min(lo[n] for n in p)==l: add(k,x,b,'Dùng chung','Tất cả phim' if len(p)==100 else ', '.join(map(str,sorted(p))),l)
    for n in sorted((n for n in I if lo[n]==l),key=thutu.get):
        for k,x,b in F[n]['moi']: add(k,x,b,n,None,l)
        add('K',f'Nhạc chủ đề phim {n}: {I[n][9].capitalize()}',False,n,None,l)
assert len({r[0] for r in rows})==len(rows) and not {r[0] for r in rows}&set(KHO)
assert len({r[1].lower() for r in rows})==len(rows)
# món bổ sung khi làm lô 2 (chỉ có tiếng và nhạc): bo-sung.json gồm [mã, tên, loại, lô, dùng cho]
rows+=[[m,t,l,'Dùng chung',d,'Bắt buộc',lo_,'Chưa dựng'] for m,t,l,lo_,d in json.load(open('bo-sung.json',encoding='utf8'))]
assert len({r[0] for r in rows})==len(rows) and len({r[1].lower() for r in rows})==len(rows)
lai=collections.defaultdict(list)
for n in sorted(F):
    for m in dict.fromkeys(F[n]['lai']): lai[m].append(n)
# --- Excel
FN='Arial'; f=lambda **k:Font(name=FN,size=k.pop('size',10),**k)
MAU='1F4E5F'; HD=PatternFill('solid',fgColor=MAU); NEN=PatternFill('solid',fgColor='E8F1F4'); VANG=PatternFill('solid',fgColor='FFF4D6')
VIEN=Side(style='thin',color='D9D9D9'); O=Border(bottom=VIEN); TREN=Border(top=Side(style='medium',color=MAU))
W=Alignment(wrap_text=True,vertical='top'); G=Alignment(horizontal='center',vertical='top',wrap_text=True)
def head(ws,r,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.fill=HD; c.font=f(bold=True,color='FFFFFF'); c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center' if i>1 else 'left')
    ws.row_dimensions[r].height=32
def cot(ws,w):
    for i,x in enumerate(w,1): ws.column_dimensions[CL(i)].width=x
def trang(ws,ngang=True,lap='1:1'):
    ws.page_setup.orientation='landscape' if ngang else 'portrait'; ws.page_setup.paperSize=9; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
    ws.sheet_properties.pageSetUpPr.fitToPage=True
    if lap: ws.print_title_rows=lap
wb=Workbook(); N=len(rows)+1; NL=len(lai)+1; NK=len(KHO)+1; NM=101
R=lambda c:f"'Tài sản mới'!${c}$2:${c}${N}"
L=lambda c:f"'Dùng lại từ kho'!${c}$2:${c}${NL}"
Q=lambda c:f"'Kho cũ'!${c}$2:${c}${NK}"
T=lambda c:f"'100 chủ đề'!${c}$2:${c}${NM}"
muc=lambda ws,r,t:setattr(ws.cell(r,1,t),'font',f(bold=True,size=12,color=MAU))
def tong(ws,r,a,cols,het):
    ws.cell(r,1,'Tổng')
    for c in cols: ws[f'{c}{r}']=f'=SUM({c}{a}:{c}{r-1})'; ws[f'{c}{r}'].number_format='#,##0'
    for j in range(1,het+1): c=ws.cell(r,j); c.font=f(bold=True); c.border=TREN; c.fill=NEN
ws=wb.active; ws.title='Tổng kết'; ws.sheet_view.showGridLines=False
ws['A1']='100 chủ đề phim dài "Nếu Bi… Thì…" và kho tài sản'; ws['A1'].font=f(bold=True,size=15,color=MAU)
ws['A2']='Kênh Bi Đến Rồi. Phim ngang 16:9, dài 12 đến 18 phút.'; ws['A2'].font=f(color='595959')
for i,(a,x) in enumerate([('Số chủ đề',f"=COUNT({T('A')})"),('Món mới cho 100 phim',f"=COUNTA({R('A')})"),('Trong đó bắt buộc',f'=COUNTIFS({R("F")},"Bắt buộc")'),('Trong đó thêm cho đa dạng',f'=COUNTIFS({R("F")},"Đa dạng")'),('Món cũ lấy ra dùng lại',f"=COUNTA({L('A')})"),('Kho cũ',f"=COUNTA({Q('A')})"),('Đã dựng xong',f'=COUNTIFS({R("H")},"Xong")'),('Điểm QA trung bình',f'=AVERAGE({R("I")})'),('Điểm QA thấp nhất',f'=MIN({R("I")})')],4):
    ws.cell(i,1,a).font=f(); c=ws.cell(i,2,x); c.font=f(bold=True,size=12); c.number_format='0.0' if 'Điểm' in a else '#,##0'; c.alignment=Alignment(horizontal='right')
    for j in(1,2): ws.cell(i,j).fill=NEN; ws.cell(i,j).border=O
r=14; muc(ws,r,'Theo loại món'); r+=1
head(ws,r,['Loại','Riêng từng phim','Dùng chung','Món mới','Bắt buộc','Dùng lại từ kho','Kho cũ','Kho hiện có','Đã xong','QA trung bình','QA thấp nhất']); a0=r+1
for t in LOAI:
    r+=1
    v=[t,f'=D{r}-C{r}',f'=COUNTIFS({R("C")},A{r},{R("D")},"Dùng chung")',f'=COUNTIFS({R("C")},A{r})',f'=COUNTIFS({R("C")},A{r},{R("F")},"Bắt buộc")',f'=COUNTIFS({L("C")},A{r})',f'=COUNTIFS({Q("C")},A{r})',f'=D{r}+G{r}',f'=COUNTIFS({R("C")},A{r},{R("H")},"Xong")',f'=IF(D{r}=0,"–",AVERAGEIFS({R("I")},{R("C")},A{r}))',f'=IF(D{r}=0,"–",_xlfn.MINIFS({R("I")},{R("C")},A{r}))']
    for j,x in enumerate(v,1): c=ws.cell(r,j,x); c.font=f(bold=j==4); c.border=O; c.number_format='0.0' if j>9 else '#,##0'; c.alignment=Alignment(horizontal='right' if j>1 else 'left')
r+=1; tong(ws,r,a0,'BCDEFGHI',11); ws[f'J{r}']=f'=AVERAGE({R("I")})'; ws[f'K{r}']=f'=MIN({R("I")})'; ws[f'J{r}'].number_format=ws[f'K{r}'].number_format='0.0'
r+=3; ws.row_breaks.append(Break(id=r-1)); muc(ws,r,'Theo lô 10 phim'); r+=1
head(ws,r,['Lô','Số phim','Món mới','Bắt buộc','Số phút phim','Phim, xếp theo thứ tự làm']); ws.merge_cells(start_row=r,start_column=6,end_row=r,end_column=8); b0=r+1
for l in range(1,11):
    r+=1; ps=sorted((n for n in I if lo[n]==l),key=thutu.get)
    for j,x in enumerate([l,f'=COUNTIFS({T("D")},A{r})',f'=COUNTIFS({R("G")},A{r})',f'=COUNTIFS({R("G")},A{r},{R("F")},"Bắt buộc")',f'=SUMIFS({T("O")},{T("D")},A{r})',', '.join(map(str,ps))],1):
        c=ws.cell(r,j,x); c.font=f(bold=j==3); c.number_format='"Lô "0' if j==1 else '#,##0'; c.alignment=Alignment(horizontal='left' if j in(1,6) else 'right',indent=1 if j==6 else 0)
    ws.merge_cells(start_row=r,start_column=6,end_row=r,end_column=8)
    for j in range(1,9): ws.cell(r,j).border=O
r+=1; tong(ws,r,b0,'BCDE',8)
r+=3; muc(ws,r,'Cách đọc bảng')
for t in ['Bắt buộc: thiếu món đó thì phim không kể được luật chính. Đa dạng: có thêm thì phim đỡ lặp hình, cần gấp thì bớt được.',
 'Trang "Tài sản mới" ghi điểm từng món, cách chấm và tên tệp trong repo bi-video. Đổi cột Trạng thái hoặc Điểm QA ở đó thì các con số ở trang này tự tính lại.',
 'Hình: Claude chấm bằng mắt trên ảnh mẫu, máy đo kiểm lỗi dựng. Tiếng và nhạc: chỉ có máy đo, chưa có người nghe, nên tối đa 8 điểm.',
 'Mỗi lô có đủ 10 nhóm, nên 10 phim liền nhau không giống nhau. Lô 1 và lô 2 có đủ các ý chủ kênh đã nêu.',
 'Dòng nền vàng là phim lô 1, nên làm trước. Dòng nền xanh nhạt ở trang "Tài sản mới" là món dùng chung.',
 'Món dùng chung chỉ đếm một lần, xếp vào lô đầu tiên cần tới nó.',
 'Đồ đứng tên một phim vẫn dùng lại được cho phim khác khi viết kịch bản.',
 'Danh sách dùng lại từ kho là mức tối thiểu. Hiệu ứng, máy quay, tiếng động cũ dùng tự do nên không liệt kê.',
 'Đã chạy thử 86 bối cảnh cũ ở khung ngang: không cảnh nào lỗi hay hở mép, nên không phải dựng lại.',
 'Số món bóc từ dàn ý. Khi viết kịch bản chi tiết, mỗi phim có thể thêm bớt vài món.',
 'Điểm hài, điểm hình (1 đến 10) và mức dễ tìm là đánh giá của Claude, không phải số đo lượt xem hay lượt tìm.',
 'Giọng kể vẫn là giọng Bi đang dùng, không tính vào tài sản.']:
    r+=1; c=ws.cell(r,1,'• '+t); c.font=f(); c.alignment=W; ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); ws.row_dimensions[r].height=14*math.ceil(len(t)/140)+3
cot(ws,(30,15,14,13,13,15,12,14,11,12,12)); trang(ws,True,None)
# --- 100 chủ đề
ws=wb.create_sheet('100 chủ đề')
C=['Phim','Tên video','Nhóm','Lô','Thứ tự làm','Món mới','Bắt buộc','Dùng lại','Skill của Bi','Luật kỳ lạ','Cảnh mở (15 giây đầu)','Leo thang','Cái giá','Gỡ rối và cú lật','Phút','Câu chốt','Chữ trên bìa','Kiểu kết','Điểm hài','Điểm hình','Dễ tìm','Số liệu thật','Lưu ý']
wd=(7,36,20,6,8,8,8,8,28,32,34,50,36,40,7,30,20,12,8,8,9,15,38); head(ws,1,C)
TIM={'C':'Cao','V':'Vừa','T':'Thấp'}
for i in range(2,102):
    n=i-1; m=I[n]; sk='; '.join(x for k,x,b in F[n]['moi'] if k=='P')
    v=[n,m[2],NHOM[m[1]],lo[n],thutu[n],f'=COUNTIFS({R("D")},A{i})',f'=COUNTIFS({R("D")},A{i},{R("F")},"Bắt buộc")',len(dict.fromkeys(F[n]['lai'])),sk,m[3],m[4],m[5],m[6],m[7],int(m[11]),m[8],m[9],m[10],int(m[12]),int(m[13]),TIM[m[14]],m[15] or 'Tra khi viết',m[16] or None]
    for j,x in enumerate(v,1):
        c=ws.cell(i,j,x); c.font=f(bold=j==2); c.alignment=G if j in(1,4,5,6,7,8,15,18,19,20,21,22) else W; c.border=O
        if lo[n]==1: c.fill=VANG
    ws.row_dimensions[i].height=13.5*max(math.ceil(len(str(x))*1.14/w) for x,w in zip(v,wd) if x and not str(x).startswith('='))+6
cot(ws,wd); ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:{CL(len(C))}{NM}'; trang(ws)
# --- Số món theo phim
ws=wb.create_sheet('Số món theo phim'); MOI=[t for t in LOAI if t not in('Bộ ghép khác','Khung hình, chữ')]
head(ws,1,['Phim','Tên video','Lô']+MOI+['Tổng món riêng','Món dùng chung cần có','Món cũ dùng lại']); nc=3+len(MOI)
for i in range(2,102):
    ws.cell(i,1,f"='100 chủ đề'!A{i}"); ws.cell(i,2,f"='100 chủ đề'!B{i}"); ws.cell(i,3,f"='100 chủ đề'!D{i}")
    for j in range(4,nc+1): ws.cell(i,j,f'=COUNTIFS({R("D")},$A{i},{R("C")},{CL(j)}$1)')
    ws.cell(i,nc+1,f'=SUM(D{i}:{CL(nc)}{i})')
    ws.cell(i,nc+2,f'=COUNTIFS({R("E")},"Tất cả phim")+SUMPRODUCT(--ISNUMBER(SEARCH(", "&$A{i}&",",", "&{R("E")}&",")))')
    ws.cell(i,nc+3,f"='100 chủ đề'!H{i}")
    for j in range(1,nc+4):
        c=ws.cell(i,j); c.font=f(bold=j==nc+1); c.border=O; c.number_format='0;-0;"–"' if j>3 else 'General'
        c.alignment=Alignment(vertical='top',wrap_text=True) if j==2 else Alignment(horizontal='center',vertical='top')
        if lo[i-1]==1: c.fill=VANG
    ws.row_dimensions[i].height=13.5*math.ceil(len(I[i-1][2])*1.1/50)+4
i=102; ws.cell(i,2,'Tổng món riêng')
for j in range(4,nc+2): ws.cell(i,j,f'=SUM({CL(j)}2:{CL(j)}{NM})').alignment=Alignment(horizontal='center'); ws.cell(i,j).number_format='#,##0'
for j in range(1,nc+4): c=ws.cell(i,j); c.font=f(bold=True); c.border=TREN; c.fill=NEN
cot(ws,(7,50,6)+(11,)*len(MOI)+(12,13,12)); ws.row_dimensions[1].height=46; ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:{CL(nc+3)}{NM}'; trang(ws)
# --- Tài sản mới
import pathlib; TS=pathlib.Path(__file__).resolve().parents[2]/'tai-san'; QA={x['ma']:x for x in json.load(open(TS/'qa-dai.json',encoding='utf8'))}; assert {x[0] for x in rows}=={*QA},'mã trong bảng và trong kho phải khớp'
assert all(QA[x[0]]['ten']==x[1] for x in rows)
ws=wb.create_sheet('Tài sản mới'); head(ws,1,['Mã','Tên món','Loại','Phim','Dùng cho phim','Mức','Lô','Trạng thái','Điểm QA','Cách chấm','Tệp'])
for i,x in enumerate(rows,2):
    q=QA[x[0]]; x=[*x[:7],'Xong' if q['diem']>=7 else 'Đang dựng',q['diem'],q['cach_cham'][0].upper()+q['cach_cham'][1:],q['tep']]
    for j,v in enumerate(x,1):
        c=ws.cell(i,j,v); c.font=f(); c.border=O; c.alignment=G if j in(4,6,7,8,9) else W
        if j==9: c.number_format='0.0'
        if x[3]=='Dùng chung': c.fill=NEN
    ws.row_dimensions[i].height=13.5*max(math.ceil(len(x[1])*1.1/54),math.ceil(len(x[4] or '')*1.05/36),1)+3
dv=DataValidation(type='list',formula1='"Chưa dựng,Đang dựng,Xong"',allow_blank=True); ws.add_data_validation(dv); dv.add(f'H2:H{N}')
ws.conditional_formatting.add(f'H2:H{N}',FormulaRule(formula=['$H2="Xong"'],fill=PatternFill('solid',bgColor='C6EFCE'),font=Font(color='006100')))
ws.conditional_formatting.add(f'H2:H{N}',FormulaRule(formula=['$H2="Đang dựng"'],fill=PatternFill('solid',bgColor='FFEB9C'),font=Font(color='7F6000')))
cot(ws,(10,54,22,13,36,11,7,14,10,30,30)); ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:K{N}'; trang(ws)
# --- Dùng lại
ws=wb.create_sheet('Dùng lại từ kho'); head(ws,1,['Mã','Tên món','Loại','Số phim dùng','Phim'])
for i,(m,p) in enumerate(sorted(lai.items(),key=lambda z:(-len(z[1]),z[0])),2):
    s='Cả 100 phim' if len(p)==100 else ', '.join(map(str,p))
    for j,v in enumerate([m,KHO[m][0],KHO[m][1],len(p),s],1): c=ws.cell(i,j,v); c.font=f(); c.border=O; c.alignment=G if j==4 else W
    ws.row_dimensions[i].height=13.5*math.ceil(len(s)*1.05/70)+3
cot(ws,(10,34,20,10,70)); ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:E{NL}'; trang(ws,False)
# --- Kho
ws=wb.create_sheet('Kho cũ'); head(ws,1,['Mã','Tên món','Loại','Dùng lại đợt này'])
for i,m in enumerate(sorted(KHO,key=lambda m:(LOAI.index(KHO[m][1]),m)),2):
    for j,v in enumerate([m,KHO[m][0],KHO[m][1],f'=IF(COUNTIFS({L("A")},A{i})>0,"Có","")'],1): c=ws.cell(i,j,v); c.font=f(); c.border=O; c.alignment=G if j==4 else W
    ws.row_dimensions[i].height=13.5*math.ceil(len(KHO[m][0])*1.05/56)+3
cot(ws,(10,56,24,14)); ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:D{NK}'; trang(ws,False)
# --- Nguồn và bản quyền
ws=wb.create_sheet('Nguồn và bản quyền'); ws.sheet_view.showGridLines=False
r=1; muc(ws,r,'Ý của chủ kênh và cách đổi để an toàn bản quyền'); r+=1; head(ws,r,['Ý ban đầu','Phim','Đổi thành','Vì sao'])
BQ=[('Bi thành người nhện',12,'Bi Nhện phép: đồ ngủ kẻ ô, nhả tơ ra bún','Người Nhện là nhân vật có bản quyền. Năng lực bám tường thì dùng thoải mái, tên và bộ đồ thì không.'),
('Venom dạy Bi',51,'Than, cục nhầy đội nón lá, mắt tròn','Venom là nhân vật có bản quyền. Than có hình dáng, tính nết riêng.'),
('Mike Tyson dạy Bi 10 năm boxing',21,'Bác Búa, nhà vô địch hạng nặng hư cấu','Không dùng tên, mặt, giọng của người thật đang sống.'),
('Bi thành siêu nhân',11,'Bi quấn khăn tắm mẹ khâu','Không chữ S, không quần đỏ, không bộ đồ của hãng phim.'),
('Trương Tam Phong dạy Bi võ công',31,'Giữ nguyên tên, tạo hình riêng','Nhân vật trong truyền thuyết. Chỉ tránh tình tiết và chiêu thức trong truyện Kim Dung.'),
('Bi thành khổng lồ',1,'Giữ nguyên','Ý chung, không thuộc về ai.'),('Bi biết tàng hình',2,'Giữ nguyên','Ý chung, không thuộc về ai.')]
for v in BQ:
    r+=1
    for j,x in enumerate(v,1): c=ws.cell(r,j,x); c.font=f(); c.border=O; c.alignment=G if j==2 else W
    ws.row_dimensions[r].height=13.5*max(math.ceil(len(v[2])*1.1/44),math.ceil(len(v[3])*1.1/70),math.ceil(len(v[0])*1.1/32))+4
r+=3; muc(ws,r,'Số liệu thật dùng để giải thích trong phim'); r+=1; head(ws,r,['Mã và nội dung','Phim','Dùng được gì','Nguồn'])
NG=[('KH1','Phóng to thì nặng nhanh hơn khỏe. Người cao gấp 10 lần sẽ gãy xương đùi khi bước.','Haldane, 1926: https://www.cs.utexas.edu/~witchel/380L/papers/right-size.html'),
('KH2','Tàng hình thật thì mù, vì ánh sáng đi xuyên qua mắt.','https://www.tes.com/news/superheroes ; https://en.wikipedia.org/wiki/The_Invisible_Man'),
('KH3','Muốn bám tường như tắc kè, người lớn cần miếng dính phủ 40% cơ thể, hoặc giày cỡ 145.','https://www.cam.ac.uk/research/news/why-spider-man-cant-exist-geckos-are-size-limit-for-sticking-to-walls ; https://www.eurekalert.org/news-releases/701020'),
('KH4','Chạy bằng 1% tốc độ ánh sáng cần năng lượng của khoảng 150 triệu bánh kẹp phô mai.','https://macleans.ca/society/science/the-science-of-superheroes'),
('KH5','Thu nhỏ 70 lần thì da giảm khoảng 5.000 lần, khối lượng giảm khoảng 350.000 lần, nên mất nhiệt rất nhanh.','https://magazine.uchicago.edu/9612/9612LaBarbera2.html'),
('KH6','Gióng ăn bảy nong cơm, ba nong cà.','https://tienphong.vn/giao-duc/thanh-giong-chuyen-trong-sgk-con-thieu-192814.tpo'),
('KH7','Lịch tập quyền anh dậy từ 4 giờ sáng, khoảng 2.000 lần gập bụng. Nguồn thứ cấp, nên kể là "nghe nói rằng".','https://bigjoeegan.com/mike-tysons-training-routine-diet/'),
('KH8','Truyền thuyết về Trương Tam Phong.','https://en.wikipedia.org/wiki/Zhang_Sanfeng ; https://wuxiasociety.com/zhang-sanfeng/'),
('KH9','Tây Du Ký gốc thuộc phạm vi công cộng.','https://pdsh.fandom.com/wiki/Sun_Wukong'),
('KH10','Trọng lực Mặt Trăng bằng 1/6 Trái Đất, nhảy cao khoảng 6 lần.','https://www.space.com/how-high-can-jump-on-other-worlds'),
('KH11','Chia đôi mãi thì không bao giờ hết. Toán phổ thông.','Không cần nguồn'),
('KH12','Số ván cờ có thể có được ước tính khoảng 10 mũ 120.','https://mathworld.wolfram.com/ShannonNumber.html')]
for k,t,u in NG:
    r+=1; p=', '.join(str(n) for n in I if I[n][15]==k); assert p,k
    for j,x in enumerate([k,p,t,u],1): c=ws.cell(r,j,x); c.font=f(); c.border=O; c.alignment=G if j==2 else W
    ws.row_dimensions[r].height=13.5*max(math.ceil(len(t)*1.1/44),sum(math.ceil(len(z)*1.15/70) for z in u.split(' ; ')))+4
r+=2; c=ws.cell(r,1,'Các phim còn lại chưa gắn số liệu. Khi viết kịch bản, câu nào nói như sự thật thì tra nguồn trước.'); c.font=f(); 
cot(ws,(32,9,44,70)); trang(ws,True,None)
OUT=str(pathlib.Path(__file__).resolve().parent.parent/'BI_DEN_ROI_100_PHIM_DAI.xlsx'); wb.save(OUT); json.dump({'rows':rows,'lo':lo,'thutu':thutu},open('ket-qua.json','w'),ensure_ascii=False)
Z=collections.Counter; print(len(rows),Z(x[5] for x in rows),sorted(Z(x[6] for x in rows).items()),Z(x[2] for x in rows),'lại',len(lai),'chung',sum(x[3]=='Dùng chung' for x in rows))
for l in range(1,11): print(l,[(n,I[n][10][0]) for n in sorted((n for n in I if lo[n]==l),key=thutu.get)])
