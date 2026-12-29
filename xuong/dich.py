"""Dịch kịch bản thành bảng dựng phim.   python3 xuong/dich.py <thư mục phim> [thư mục tạm]
Chưa có giọng: ra loi.txt cho bước đọc và phim.json với thời gian ước lượng. Có giong.flac + giong.json: canh từng cảnh theo giọng thật,
ra phim.json, phu-de.srt, seo.json. Cú pháp kịch bản: xuong/README.md"""
import sys, re, json, pathlib, math
G = pathlib.Path(__file__).resolve().parent.parent; KHO = G / 'tai-san'
SET = {'LH': 'Lớp học', 'HL': 'Hành lang trường', 'HT': 'Hội trường trường học', 'ST': 'Sân trường và cổng trường', 'TV': 'Thư viện', 'PK': 'Phòng khách nhà Bi', 'PN': 'Phòng ngủ của Bi', 'BE': 'Bếp và bàn ăn nhà Bi', 'SN': 'Sân vườn nhà Bi', 'NB': 'Nhà ông bà ở quê', 'QB': 'Quán bún của mẹ', 'XM': 'Tiệm sửa xe của bố', 'TH': 'Tiệm tạp hóa và kẹo', 'QN': 'Quán net', 'VP': 'Văn phòng', 'NH': 'Ngân hàng thị trấn', 'TX': 'Trạm xá và nhà dưỡng lão', 'NX': 'Nhà hàng xóm', 'PC': 'Phố thị trấn', 'NT': 'Ngã tư đông xe', 'QT': 'Quảng trường', 'CH': 'Chợ', 'DL': 'Đường làng', 'DR': 'Đồng ruộng', 'SB': 'Bến sông và cầu gỗ', 'BI': 'Bãi biển, làng chài', 'HO': 'Hồ và ao làng', 'DA': 'Cây đa, giếng nước, đình làng', 'CV': 'Công viên, vườn hoa', 'NU': 'Đồi núi, vách đá', 'RU': 'Rừng và rừng tre', 'SC': 'Sân bóng, sân thi đấu', 'SK': 'Sân khấu hội làng', 'MN': 'Mái nhà phố', 'XB': 'Trong xe buýt', 'TD': 'Toa tàu đêm', 'MA': 'Trên mây', 'GM': 'Thế giới giấc mơ', 'LR': 'Phố trên lưng rùa', 'LT': 'Làng tuyết', 'PH': 'Nhà phú hộ thời xưa', 'CU': 'Phủ quan thời xưa', 'CUV': 'Cung vua', 'QR': 'Quán trọ trên đồi', 'N13': 'Căn nhà cũ số 13', 'GAQ': 'Ga đồ vật bị lãng quên', 'PT': 'Phòng tắm', 'CONG': 'Trong đường cống', 'BM': 'Lò bánh mì'}
BIEN = {'PC:dem': 'phố đêm đèn lồng', 'PC:tet': 'phố ngày Tết', 'PC:thu': 'phố mùa thu lá vàng', 'PC:mua': 'phố sau cơn mưa', 'PC:doc': 'phố dốc trên đồi', 'PC:song': 'phố ven sông', 'PC:co': 'phố cổ mái ngói', 'PC:tap': 'khu tập thể cũ', 'PK:tet': 'ngày Tết', 'PK:toi': 'buổi tối mất điện', 'LH:my': 'phòng mỹ thuật', 'PN:dem': 'phòng ngủ đêm trăng', 'PN:mit': 'phòng chung với Mít', 'SN:hoa': 'vườn mùa hoa', 'DL:dem': 'đường làng đêm trăng', 'DL:gat': 'đường đất mùa gặt', 'CH:dem': 'chợ đêm', 'ST:he': 'sân trường mùa hè', 'BE:tet': 'bếp ngày Tết', 'BE:cui': 'bếp củi ngoài hiên', 'QT:hoi': 'quảng trường lễ hội', 'SC:nha': 'nhà thi đấu trong nhà', 'CV:thu': 'công viên mùa thu', 'NX:hoa': 'nhà vườn đầy hoa'}
TROI = {'trua': 'nắng trưa', 'chieu': 'nắng chiều', 'dem': 'đêm trăng', 'sang': 'bình minh', 'u': 'âm u', 'mua': 'mưa', 'sao': 'đêm đầy sao', 'bao': 'bão', 'thu': 'mùa thu', 'mo': 'bầu trời giấc mơ'}
DEN = {'dem': 'đêm đèn đường', 'sao': 'đêm đèn đường', 'toi': 'trong nhà ban đêm', 'kich': 'kịch tính', 'ma': 'ma mị nhẹ', 'hoi': 'lễ hội', 'nho': 'ánh sáng ký ức'}
VAI = {'BI': 'Bi', 'BIH': 'Bi – bộ đồng phục đi học', 'BIN': 'Bi – bộ đồ ngủ', 'BIM': 'Bi – bộ áo mưa', 'BIA': 'Bi – bộ áo ấm mùa đông', 'BIT': 'Bi – bộ đồ Tết', 'BIS': 'Bi – bộ đồ thể thao', 'BIX': 'Bi – bộ đồ thời xưa', 'MI': 'Mít, em gái Bi', 'MIN': 'Mít – bộ đồ ngủ', 'ME': 'Mẹ', 'MEN': 'Mẹ – bộ đồ ngủ', 'MEC': 'Mẹ – bộ đồ đi chợ', 'MET': 'Mẹ – bộ áo dài Tết', 'BO': 'Bố', 'BOX': 'Bố – bộ đồ đi làm xa', 'ON': 'Ông nội', 'BA': 'Bà ngoại', 'TN': 'Thầy Nghiêm', 'CG': 'Cô giáo trẻ', 'HP': 'Thầy hiệu trưởng', 'TR': 'Bác trưởng thôn', 'BV': 'Bác bảo vệ', 'TI': 'Tí, bạn thân', 'TIH': 'Tí – bộ đồng phục đi học', 'TIS': 'Tí – bộ đồ thể thao', 'CO': 'Cốm, bạn mới chuyển đến', 'TE': 'Tèo, đứa nghịch nhất lớp', 'TEH': 'Tèo – bộ đồng phục đi học', 'HX': 'Ông hàng xóm khó tính', 'HXN': 'Ông hàng xóm khó tính – bộ đồ ngủ', 'BC': 'Bà bán cá', 'BR': 'Bà bán rau', 'XO': 'Bác xe ôm', 'SH': 'Anh giao hàng', 'CK': 'Cô chủ tiệm kẹo', 'OC': 'Ông cụ sống một mình', 'BL': 'Bà cụ sống một mình', 'EB': 'Em bé', 'CS': 'Cô ca sĩ', 'NO': 'Bác nông dân', 'ND': 'Bác ngư dân', 'PHU': 'Phú hộ keo kiệt', 'QU': 'Ông quan', 'VU': 'Nhà vua', 'BU': 'Ông Bụt', 'NS': 'Nha sĩ', 'TA': 'Bác tài xe buýt', 'GD': 'Ông giám đốc', 'KL': 'Người khổng lồ', 'BD': 'Cái bóng', 'HA': 'Anh trai đi làm xa', 'BMI': 'Ông bán bánh mì', 'DT': 'Đối thủ làng bên', 'NHS': 'Nghệ sĩ hài', 'BS': 'Bác sĩ', 'NVN': 'Nhân viên ngân hàng', 'LS': 'Lực sĩ phòng gym', 'HOS': 'Chú họa sĩ', 'TB': 'Thầy bói đeo kính', 'CBU': 'Cô bán phở', **{f'N{i}': f'N{i}' for i in range(1, 13)}, **{f'H{i}': f'H{i}' for i in range(1, 7)}}
DIEN = {'dung': 'đứng thở', 'di': 'đi', 'chay': 'chạy', 'ngoi': 'ngồi', 'noi': 'nói chuyện', 'chi': 'chỉ tay', 'ngu': 'ngủ', 'lui': 'ngạc nhiên lùi lại', 'omb': 'cười ôm bụng', 'vay': 'vẫy tay', 'gat': 'gật và lắc đầu', 'cam': 'cầm đồ', 'nhin': 'nhìn quanh', 'nhay': 'nhảy', 'nga': 'ngã', 'day': 'đẩy và kéo', 'treo': 'trèo', 'om': 'ôm', 'khoc': 'khóc', 'quy': 'quỳ', 'an': 'ăn', 'viet': 'viết', 'quet': 'quét nhà', 'boi': 'bơi', 'xemay': 'lái xe máy', 'dapxe': 'đạp xe', 'mua': 'múa hát', 'trong': 'đánh trống', 'votay': 'vỗ tay', 'ron': 'rón rén', 'run': 'run sợ', 'nem': 'ném và bắt', 'dabong': 'đá bóng', 'be': 'bế em bé', 'cui': 'cúi chào', 'dem': 'đếm tay', 'gocua': 'gõ cửa', 'huyt': 'huýt sáo', 'lolung': 'lơ lửng'}
MAT = {'bt': 'bình thường', 'cm': 'cười mỉm', 'ct': 'cười to', 'nn': 'ngạc nhiên', 'bn': 'buồn ngủ', 'ngap': 'ngáp', 'so': 'sợ', 'kh': 'khóc', 'gi': 'giận', 'ng': 'ngượng', 'th': 'tự hào', 'nt': 'nghi ngờ', 'da': 'đau', 'sm': 'say mê', 'cg': 'cười gian', 'xiu': 'ngất', 'buon': 'buon', 'vui': 'vui', 'nguu': 'ngu', 'tinh': 'tinh', 'gao': 'gao', 'ngo': 'ngo'}
DV = {d['ten'] for d in json.loads((KHO / 'danh-muc.json').read_text('utf8')) if d['ma'][:2] in ('DO', 'DC')}; CV = {d['ten'] for d in json.loads((KHO / 'danh-muc.json').read_text('utf8')) if d['ma'][:2] == 'SV'}
MAY = ('rong', 'trung', 'can', 'thap', 'cao', 'xa', 'nghieng'); CHO = {1: [(0, 0)], 2: [(-.46, 0), (.46, 0)], 3: [(-.78, .05), (0, -.25), (.78, .05)], 4: [(-.95, -.35), (-.40, .30), (.40, .30), (.95, -.35)], 5: [(-1.1, -.2), (-.55, .3), (0, -.4), (.55, .3), (1.1, -.2)]}
NHA = 'LH HL HT TV PK PN BE QB XM TH QN VP NH TX NX PH CU CUV QR N13 PT CONG BM XB TD'.split()
class Loi(Exception): pass
def so(s): return float(s) if s else 0.
def mon(tk):
    m = re.match(r'^("[^"]+"|[=%]?[^@*/^.]+)', tk); ten = m[1]; con = tk[m.end():]; f = []; o = {'f': f}
    vt = re.search(r'@(-?[\d.]*(?:,-?[\d.]*)*)', con); con = con.replace(vt[0], '', 1) if vt else con; kk = re.search(r'\*([\d.]+)', con); con = con.replace(kk[0], '', 1) if kk else con; yy = re.search(r'/(-?[\d.]+)', con); con = con.replace(yy[0], '', 1) if yy else con
    for a in re.findall(r'\^([^\^]+)', con):
        k = re.match(r'((?:tre|cocam|codoi|mau|sang|cam|doi|to|nho|bay|lo|nam|di|toi|roi|nhay|nghieng|xoay|bong|lua|khoi|d2|m2)(?![a-z])|[a-z]+)=?(.*)$', a)
        if not k: raise Loi(f'thuộc tính lạ ^{a}')
        k, v = k[1], k[2]
        if k in ('cam', 'doi'):
            v = v.replace('_', ' ')
            if v not in DV: raise Loi(f'không có đồ vật: {v}')
        elif k == 'd2': v = DIEN[v]
        elif k == 'mon':
            if v not in ('bao', 'bun', 'ot', 'chanh', 'cam', 'cachua', 'xucxich', 'saurieng', 'rau', 'kem'): raise Loi(f'món lạ {v}')
        elif k == 'm2': v = MAT[v]
        elif k == 'chu': v = v.replace('_', ' ').replace('~', '\n')
        elif k in ('mau', 'sang', 'khoi', 'son') and v.startswith('#'): pass
        elif k == 'taydai':
            if not re.fullmatch(r'[\d.]+(~-?\d+(~[123])?)?', v): raise Loi(f'tay dài lạ {v}')
        elif k == 'mui':
            v = v.replace('_', ' ')
            if v != 'mam' and v not in DV: raise Loi(f'mùi lạ {v}')
        elif k == 're' and v:
            if v not in ('1', '2', '3', 'cachua', 'duahau', 'tochim', 'hoa'): raise Loi(f'rễ lạ {v}')
        elif k == 'cai':
            v = v or '0'
            if not re.fullmatch(r'khan|xoay(~-?\d+)?|-?\d+(~-?\d+)*', v): raise Loi(f'ngón cái lạ {v}')
        elif v: v = float(v)
        else: v = True
        if k == 'phu': o['phu'] = 1
        elif k not in ('to', 'nho', 'no', 'bien', 'nang', 'roi', 'nhay', 'run', 'lac', 'xoay', 'quay', 'nghieng', 'lo', 'bay', 'nam', 'di', 'toi', 'sang', 'mau', 'song', 'not', 'tim', 'hoi', 'than', 'bong', 'zz', 'ngu', 'khoi', 'lua', 'dien', 'gio', 'cam', 'doi', 'cocam', 'codoi', 'd2', 'm2', 'chu', 'ghe', 'bet', 'toc', 'tocbay', 'moc', 'khet', 'bitmui', 'co', 'rang', 'son', 'am', 'lanh', 'hoabong', 'may', 'khongmay', 'ho', 'mon', 'banh', 'cai', 'kinh', 'cay', 'gia', 'tre', 'taydai', 'cala', 'chumbong', 'mui', 'kepmui', 're'): raise Loi(f'thuộc tính lạ ^{k}')
        else: f.append([k, v])
    dm = con.split('^')[0].split('.')[1:]
    if yy: o['y'] = float(yy[1])
    if kk: o['k'] = float(kk[1])
    if vt: q = [so(a) for a in vt[1].split(',')] + [None] * 3; o['x'], o['z'], o['r'] = q[0], q[1] or 0., q[2]
    if ten[0] == '"': o.update(loai='chu', ten=ten[1:-1].replace('_', ' '))
    elif ten[0] == '=':
        o.update(loai='vat', ten=ten[1:].replace('_', ' '))
        if o['ten'] not in DV: raise Loi(f'không có đồ vật: {o["ten"]}')
    elif ten[0] == '%':
        o.update(loai='con', ten=ten[1:].replace('_', ' '))
        if o['ten'] not in CV: raise Loi(f'không có con vật: {o["ten"]}')
    else:
        if ten not in VAI: raise Loi(f'không có vai: {ten}')
        o.update(loai='nv', ten=VAI[ten], ma=ten)
        for a in dm:
            if a in DIEN and 'd' not in o: o['d'] = DIEN[a]
            elif a in MAT: o['m'] = MAT[a]
            elif a in DIEN: o['d'] = DIEN[a]
            else: raise Loi(f'không có động tác hoặc nét mặt: {a}')
    return o
def doc(f):
    """đọc kich-ban.txt -> (đầu đề, danh sách cảnh thô)"""
    D, C, doan, cu, an = {}, [], 'mo', None, None
    for n, l in enumerate(pathlib.Path(f).read_text('utf8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('//'): continue
        if '|' not in l:
            if l.startswith('#'): doan = l[1:].strip(); continue
            k, v = l.split(':', 1); D[k.strip()] = v.strip(); continue
        try:
            a, b, c, *d = [s.strip() for s in l.split('|')] + ['']; q = {'doan': doan, 'phu': [], 'dong': n, 'may': {'kieu': 'trung'}, 'mon': [], 'tieng': [], 'chu2': None, 'giu': 0.}
            for t in a.split():
                if t[0] == '*': q['phu'].append(t[1:]); continue
                if t.startswith('vong'): q['may']['vong'] = float(t[4:] or 50); continue
                k = re.match(r'^(rong|trung|can|thap|cao|xa|nghieng)(\d*)([-+<>!]*)$', t)
                if k:
                    q['may']['kieu'] = k[1]; q['may']['dich'] = [int(x) - 1 for x in k[2]]; q['di2'] = k[3]; continue
                s, *z = t.split('~'); g = s.split(':')[0]
                if g not in SET: raise Loi(f'bối cảnh hoặc góc máy lạ: {t}')
                nha = g in NHA and s != 'NX:hoa'
                cu = {'canh': SET[g] + (f' – {BIEN[s]}' if ':' in s else ''), 'ma': g, 'troi': TROI.get(z[0]) if z and not nha else None, 'den': DEN.get({'bao': 'toi', 'mua': 'toi', 'dem': 'toi', 'sao': 'toi'}.get(z[0], z[0]) if nha else z[0]) if z else None}
            q.update({k: v for k, v in cu.items() if v}); q['mon'] = [mon(t) for t in re.findall(r'"[^"]+"[^\s]*|\S+', b)]
            for t in re.findall(r'~([A-Z]{2}\d+)(?:@([\d.]+))?(?::(-?\d+))?', c + ' ' + ' '.join(d)): q['tieng'].append([t[0], so(t[1]), so(t[2])])
            m = re.search(r'!!(.+?)\s*(?=$|~|\+\d*\.?\d+s)', c); q['chu2'] = m[1].strip() if m else None
            g = re.search(r'\+(\d*\.?\d+)s', c); q['giu'] = float(g[1]) if g else 0.
            q['loi'] = re.sub(r'\s+', ' ', re.sub(r'!!.+?(?=$|~|\+\d*\.?\d+s)|~[A-Z]{2}\d+(@[\d.]+)?(:-?\d+)?|\+\d*\.?\d+s', '', c)).strip(); C.append(q)
        except (Loi, KeyError, ValueError) as e: raise SystemExit(f'{f} dòng {n}: {e}\n  {l}')
    for q in C:   # tự xếp chỗ
        tu = [o for o in q['mon'] if 'x' not in o]; S = CHO.get(len(tu)) or [(-1.5 + 3 * i / max(1, len(tu) - 1), -.5 if i % 2 else .15) for i in range(len(tu))]
        for o, (x, z) in zip(tu, S): o['x'], o['z'] = x, z
        for o in q['mon']:
            if o.get('r') is None: o['r'] = round(-o['x'] * 16, 1) if o['loai'] != 'chu' else 0
        gian(q['mon'])
    return D, C
def gian(M):
    """nhiều người cùng đi trong một cảnh: giữ thứ tự và khoảng cách ở điểm dừng, khỏi chập vào nhau"""
    N = sorted([o for o in M if o['loai'] == 'nv' or (o['loai'] == 'con' and not re.search('Đom|Chim|Quạ|Bướm|Cá|Vẹt|Ong', o['ten']))], key=lambda o: o['x']); f = lambda o: dict(o.get('f') or [])
    cuoi = lambda o: f(o).get('di', o['x']) if isinstance(f(o).get('di', o['x']), (int, float)) else o['x']
    def dat(o, x):   # nếu dừng sớm quá thì cho đi vòng ra sau lưng người kia, vẫn tới đích cũ
        if abs(x - o['x']) < .35 and abs(cuoi(o) - o['x']) >= .7: o['z'] = round((o.get('z') or 0) - .85, 2); return
        o['f'] = [[k, round(x, 2)] if k == 'di' else [k, v] for k, v in o['f']]
    if len(N) < 2 or not any('di' in f(o) for o in N) or any(o.get('d') in ('ôm', 'bế em bé') for o in N): return
    for i in range(len(N) - 2, -1, -1):
        for b in N[i + 1:]:
            a = N[i]; hep = .72 * max(1, ((a.get('k') or 1) + (b.get('k') or 1)) / 2)
            if abs((a.get('z') or 0) - (b.get('z') or 0)) > .75 or cuoi(b) - cuoi(a) >= hep - .05 or b['x'] - a['x'] < .3: continue
            if 'di' in f(b) and cuoi(b) < b['x'] and 'di' not in f(a): dat(b, cuoi(a) + hep)
            elif 'di' in f(a) and not ('di' in f(b) and cuoi(b) < b['x']): dat(a, cuoi(b) - hep)
            elif 'di' in f(b): dat(b, cuoi(a) + hep)
am = lambda s: len(re.findall(r'[^\W\d_]+', s))
sach = lambda s: s.replace('*', '')
def cum(C):
    """gộp cảnh thành cụm đọc: hết câu thì cắt, tối đa khoảng 200 ký tự"""
    R, a = [], []
    for i, q in enumerate(C):
        a.append(i); s = ' '.join(sach(C[j]['loi']) for j in a)
        if re.search(r'[.!?…]["”]?$', q['loi']) and (len(s) > 90 or q['giu'] or i + 1 == len(C) or C[i + 1]['doan'] != q['doan'] or C[i + 1].get('ma') != q.get('ma')): R.append(a); a = []
    if a: R.append(a)
    # cụm quá ngắn thì giọng dễ lệch: nhập vào cụm sau hoặc cụm trước cùng đoạn
    dai = lambda a: len(' '.join(sach(C[j]['loi']) for j in a)); i = 0
    while i < len(R):
        if dai(R[i]) < 48 and not C[R[i][-1]]['giu']:
            sau = i + 1 < len(R) and dai(R[i]) + dai(R[i + 1]) < 215 and C[R[i + 1][0]]['doan'] == C[R[i][0]]['doan']; tr = i and dai(R[i]) + dai(R[i - 1]) < 215 and not C[R[i - 1][-1]]['giu']
            if sau: R[i:i + 2] = [R[i] + R[i + 1]]; continue
            if tr: R[i - 1:i + 1] = [R[i - 1] + R[i]]; continue
        i += 1
    return R
def canh_giong(C, R, giong):
    import numpy as np, soundfile as sf
    x, sr = sf.read(giong / 'giong.flac'); x = x.mean(1) if x.ndim > 1 else x; M = json.loads((giong / 'giong.json').read_text('utf8')); h = sr // 100
    if len(M) != len(R): raise SystemExit(f'giọng có {len(M)} cụm, kịch bản có {len(R)} cụm: đọc lại giọng')
    t, dat = .12, []
    for a, m in zip(R, M):
        y = x[int(m['bat_dau'] * sr):int(m['ket_thuc'] * sr)]; n = len(y) // h; e = 20 * np.log10(np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6); im = e < e.max() - 26; P, i = [], 0
        while i < n:
            j = i
            while j < n and im[j] == im[i]: j += 1
            if im[i] and j - i >= 5 and i > 8 and j < n - 6: P.append((i / 100, j / 100))
            i = j
        W = [w for k in a for w in sach(C[k]['loi']).split() if am(w)]; dai = n / 100; ng = [i + 1 for i, w in enumerate(W[:-1]) if re.search(r'[,.!?:;…]["”]?$', w)]; moc = [(0., 0.)]; dung = []
        for k in ng:
            du = k / len(W) * dai; u = [p for p in P if p not in dung and p[0] > moc[-1][1] and abs((p[0] + p[1]) / 2 - du) < .75]
            if u: p = max(u, key=lambda p: (p[1] - p[0]) * 1.5 - .3 * abs((p[0] + p[1]) / 2 - du)); dung.append(p); moc.append((k, p[0], p[1]))
        # mốc chữ -> giây: (chữ thứ k bắt đầu ở s, chữ trước đó hết ở e)
        K = [(0, 0., 0.)] + [(k, e_, s_) for k, e_, s_ in moc[1:]] + [(len(W), dai, dai)]; bd = [0.] * (len(W) + 1); kt = [0.] * (len(W) + 1)
        for (k0, _, s0), (k1, e1, _) in zip(K, K[1:]):
            for i in range(k0, k1): bd[i] = s0 + (e1 - s0) * (i - k0) / (k1 - k0); kt[i] = s0 + (e1 - s0) * (i + 1 - k0) / (k1 - k0)
        i = 0; dat.append((t, m['bat_dau'], m['ket_thuc']))
        for k in a:
            w = [q for q in C[k]['loi'].split() if am(q)]; C[k]['tu'] = [(q, t + bd[i + j], t + kt[i + j]) for j, q in enumerate(w)]; i += len(w)
        t += dai + .15 + C[a[-1]]['giu']
    return dat, t
def uoc(C, R):
    t = .12
    for a in R:
        for k in a:
            w = [q for q in C[k]['loi'].split() if am(q)]; s = .187; C[k]['tu'] = [(q, t + j * s, t + (j + 1) * s) for j, q in enumerate(w)]; t += len(w) * s + (.12 if re.search(r'[,.!?]$', C[k]['loi']) else 0)
        t += .15 + C[a[-1]]['giu']
    return [], t
def phu_de(C, dai):
    R = []
    for q in C:
        g = []; W = q['tu']; dam = False
        for i, (w, a, b) in enumerate(W):
            mo, dong = w.count('*') and w.strip('"“(').startswith('*'), w.count('*') and re.search(r'\*[,.!?:;…"”]*$', w); do = dam or mo or '*' in w; dam = (dam or mo) and not dong; s = w.replace('*', '')
            g.append([re.sub(r'[,.:;…"“”]+', '', s), int(bool(do)), a, b, bool(re.search(r'[,.!?:;…]["”]?$', s))])
        i = 0
        while i < len(g):
            n = 0; ky = 0
            while i + n < len(g) and n < 4 and ky + len(g[i + n][0]) <= 15:
                ky += len(g[i + n][0]) + 1; n += 1
                if g[i + n - 1][4]: break
            n = max(1, n); con = len(g) - i - n
            if con == 1 and n >= 3 and not g[i + n - 1][4]: n -= 1
            k = g[i:i + n]; R.append({'t': round(k[0][2] - .02, 3), 'd': round(k[-1][3] - k[0][2], 3), 'chu': [[a[0], a[1]] for a in k]}); i += n
    for a, b in zip(R, R[1:]): a['het'] = round(min(b['t'], a['t'] + a['d'] + .45), 3)
    if R: R[-1]['het'] = round(min(dai, R[-1]['t'] + R[-1]['d'] + .5), 3)
    return R
TIENG = {'to': ('AT017', .22, -5), 'nho': ('AT065', .2, -5), 'bay': ('AT031', .12, -6), 'nam': ('AT031', .05, -9), 'nang': ('AT048', .22, -2), 'roi': ('AT139', .33, -2), 'no': ('CH11', .12, -2), 'bien': ('AT072', .5, -6), 'sang': ('AT002', .1, -8), 'rang': ('AT002', .1, -8), 'am': ('AT002', .1, -8), 'mau': ('AT025', .2, -6), 'song': ('AT008', .05, -9), 'bong': ('AT056', .15, -7), 'zz': ('AT033', .05, -9), 'lua': ('AT035', .1, -4), 'dien': ('AT019', .1, -5), 'hoi': ('CH24', .12, -5), 'than': ('CH12', .12, -5), 'tim': ('CH35', .1, -7), 'nhay': ('AT137', .05, -10), 'lac': ('AT060', .1, -9), 'khoi': ('AT024', .1, -10), 'khet': ('AT024', .1, -10)}
PHU = {'mua': ('AT014', -10), 'la': ('AT034', -10), 'laxanh': ('AT034', -10), 'tuyet': ('AT053', -10), 'keo': ('AT052', -8), 'hoa': ('AT083', -9), 'giay': ('AT037', -8), 'xu': ('AT030', -7), 'gio': ('AT021', -8), 'phao': ('AT037', -5), 'set': ('AT074', -4), 'sao': ('AT061', -9), 'lapl': ('CH35', -7), 'bong': ('AT056', -8), 'suong': ('AT022', -10), 'cauvong': ('AT051', -8), 'da': ('AT090', -7), 'bui': ('AT085', -7), 'rung': ('AT044', -4), 'ngap': ('AT021', -14), 'tat': None, 'chop': None, 'vuc': None, 'khuya': None, 'bung': None, 'hetbong': None, 'rap': None, 'nuoc': None}
DT = {'vỗ tay': ('AT145', -8), 'khóc': ('AT146', -9), 'cười ôm bụng': ('AT143', -10), 'ngã': ('AT140', -6), 'gõ cửa': ('AT151', -5), 'đánh trống': ('AT154', -6), 'huýt sáo': None, 'ngủ': ('AT142', -9), 'chạy': ('AT148', -10), 'quét nhà': None, 'ngạc nhiên lùi lại': ('AT144', -12)}
CON = {'Mèo mướp': 'AT028', 'Đàn chuột': 'AT050', 'Tương, chó của Bi': 'AT062', 'Chim sẻ': 'AT067', 'Gà trống và gà mái': 'AT076', 'Vịt': 'AT081', 'Mèo đen': 'AT087', 'Vẹt': 'AT089', 'Trâu và nghé': 'AT097', 'Quạ': 'AT101', 'Chim lớn kỳ lạ': 'AT077'}
def tieng(C, tap):
    """đặt tiếng theo hiệu ứng, động tác, cắt cảnh; giữ khoảng 2-4 tiếng mỗi 10 giây"""
    csv = {r[0]: r for r in (l.split(',') for l in (KHO / 'am-chung/phan-am.csv').read_text('utf8').splitlines()[1:])}; R = csv.get(str(tap)); ch = [m for m in R[12].split() if m != 'CH08'] if R else ['CH01', 'CH02', 'CH03']; hai = R[14].split() if R else ['CH19']; T, truoc, nv = [], {}, 0; con = set()
    def them(ma, t, db, uu):  # uu: mức ưu tiên
        T.append([round(max(0, t), 3), ma, db, uu])
    for i, q in enumerate(C):
        a, d = q['t'], q['giay']; moi = i and q['canh'] != C[i - 1]['canh']
        if moi: them(ch[2 + nv % (len(ch) - 2)] if nv % 2 and len(ch) > 2 else 'CH01', a - .14, -7, 2); nv += 1
        elif i and i % 3 == 0: them('CH02' if i % 2 else 'CH01', a - .10, -11, 1)
        for ma, t, db in q['tieng']: them(ma, a + t, db - 3, 5)
        for o in q['mon']:
            for k, _ in o['f']:
                if k in TIENG: m, u, db = TIENG[k]; them(m, a + u * d, db - (4 if o.get('phu') else 0), 3)
            if o.get('d') in DT and DT[o['d']]: them(DT[o['d']][0], a + .05, DT[o['d']][1], 2)
            if o['loai'] == 'con' and o['ten'] in CON and o['ten'] not in con: them(CON[o['ten']], a + .2, -8, 3); con.add(o['ten'])
            if o['loai'] == 'chu': them('CH12', a + .05, -4, 3)
        for p in q['phu']:
            if PHU.get(p): them(PHU[p][0], a, PHU[p][1], 3)
        if q['chu2']: them('CH12', a + .06, -4, 4)
    T.sort(key=lambda r: (-r[3], r[0])); G_, cu = [], {}
    for t, ma, db, uu in T:
        if any(abs(t - g[0]) < (.18 if uu > 2 else .5) for g in G_) and uu < 5: continue
        if ma in cu and min(abs(t - c) for c in cu[ma]) < (1.2 if uu == 5 else 4. if ma.startswith('AT') else .9): continue
        if uu < 4 and sum(abs(t - g[0]) < 2.5 for g in G_) >= 3: continue
        G_.append((t, ma, db)); cu.setdefault(ma, []).append(t)
    return sorted(G_)
def giay_srt(t): m = int(round(t * 1000)); return f'{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}'
def main(thu, tam=None):
    thu = pathlib.Path(thu); tam = pathlib.Path(tam or thu); tam.mkdir(parents=True, exist_ok=True); D, C = doc(thu / 'kich-ban.txt'); R = cum(C); tap = int(D['tap'])
    if 921 <= tap <= 930 and tap!=923:
        # Short isolated utterances lose speaker identity. Keep every scene and all CTA text.
        k = 0
        size = lambda row: sum(len(C[j]['loi'])+1 for j in row)
        while k < len(R)-1:
            if size(R[k]) < 43:
                if k > 0 and size(R[k-1])+size(R[k]) < 170:
                    R[k-1].extend(R.pop(k))
                    continue
                if size(R[k])+size(R[k+1]) < 170 and 'Đăng ký kênh' not in C[R[k+1][0]]['loi']:
                    R[k].extend(R.pop(k+1))
            k += 1
    # Reflow failed lines with the adjacent sentence, without changing on-screen words.
    fix = {921: ['Bố trợn mắt, Bi mếu máo'], 924: ['Bi xin mượn chiếc thìa nhỏ'],
           926: ['Đến vũng bùn, Bi nghĩ ra cách']}
    for start in fix.get(tap, []):
        for k in range(len(R)-1):
            if C[R[k][0]]['loi'].startswith(start):
                R[k].extend(R.pop(k+1))
                break
    if tap == 930:
        # Context reflow for the two exact failed takes only (same scenes and original words).
        # First join the complete preceding setup; second join the next reaction.
        for prefix, direction in [('Phao nhúc nhích.', -1), ('Bi nhấc chai mồi lên rồi thả lại.', 1)]:
            for k, group in enumerate(R):
                if C[group[0]]['loi'].startswith(prefix):
                    if direction < 0 and k > 0:
                        R[k-1].extend(R.pop(k))
                    elif direction > 0 and k+1 < len(R):
                        R[k].extend(R.pop(k+1))
                    break
    # Social-only QA: avoid high-angle camera clipping through indoor ceilings.
    if 901 <= tap <= 920:
        for q in C:
            if q['may']['kieu'] == 'cao' and re.match(r'^(Lớp học|Hành lang|Hội trường|Thư viện|Phòng|Bếp|Quán|Tiệm|Văn phòng|Ngân hàng|Trạm xá|Trong xe buýt|Toa tàu|Nhà phú hộ|Phủ quan|Cung vua|Căn nhà|Lò bánh)', q['canh']):
                q['may']['kieu'] = 'trung'
    (tam / 'loi.txt').write_text('\n\n'.join(' '.join(sach(C[k]['loi']) for k in a) for a in R) + '\n', 'utf8'); co = (tam / 'giong.json').exists()
    dat, het = canh_giong(C, R, tam) if co else uoc(C, R); duoi = float(D.get('duoi', 1.4)); dai = math.ceil((het + duoi) * 15) / 15
    # Keep the complete recording. Distribute any timing correction across the existing story beats.
    if 921 <= tap <= 930 and co and not (150 <= dai <= 175):
        pauses = [C[a[-1]] for a in R if C[a[-1]]['giu'] > 0]
        if pauses:
            delta = (min(173.,max(152.,dai))-dai)/len(pauses)
            for slot in pauses:
                slot['giu'] = min(.90, max(.04,slot['giu']+delta))
            dat,het = canh_giong(C,R,tam)
            dai = math.ceil((het+duoi)*15)/15
    # Preserve narration and minimum 150 s on rerenders of held episodes 906 and 918.
    if tap in (906, 918) and co and dai < 150:
        dai = 150.0
    for i, q in enumerate(C): q['t'] = 0. if i == 0 else round(max(0, q['tu'][0][1] - .07) * 15) / 15 if q['tu'] else None
    for i, q in enumerate(C):
        b = C[i + 1]['t'] if i + 1 < len(C) else dai; q['khung'] = max(2, int(round((b - q['t']) * 30))); q['giay'] = round(q['khung'] / 30, 4); q['i'] = i
        k = q.pop('di2', ''); mv = {'+': 'vao', '-': 'ra', '<': 'trai', '>': 'phai'}.get(k[:1]) or (('vao', 'ra', 'phai', 'vao', 'trai')[i % 5]); q['di'] = [mv, 1 if '!' in k or 'rung' in q['phu'] or any(f[0] in ('nang', 'roi') for o in q['mon'] for f in o['f']) else 0]
    chu = phu_de(C, dai); NH = [{'chu': q['chu2'], 't': round(q['t'] + .08, 3), 'd': min(1.15, q['giay'] - .05), 'y': .11 if q['may']['kieu'] == 'can' else .15, 'co': 280, 'g': (-.08, .06, -.05)[q['i'] % 3], 'm': ('#ffe14a', '#ff4a3d', '#7df0ff')[q['i'] % 3]} for q in C if q['chu2']]; doan = []
    for q in C:
        if not doan or doan[-1][0] != q['doan']: doan.append([q['doan'], q['t']])
    T = tieng(C, tap)
    ra = {'tap': tap, 'ten': D['ten'], 'dai': dai, 'canh': [{k: q[k] for k in ('canh', 'troi', 'den', 'may', 'mon', 'phu', 'giay', 'khung', 't', 'di', 'loi') if k in q} for q in C], 'chu': chu, 'nhan': NH, 'tieng': T, 'doan': doan, 'giong': dat, 'bia': {'dong': D['bia'].split('/'), 'canh': int(D.get('bia_canh', 1)) - 1, 'luc': float(D.get('bia_luc', .6)), 'nang': float(D.get('bia_nang', 0))}}
    (tam / 'phim.json').write_text(json.dumps(ra, ensure_ascii=False), 'utf8')
    c = sum(am(q['loi']) for q in C); print(f"tập {tap} {D['ten']}: {len(C)} cảnh, {c} chữ, {dai:.1f} giây{'' if co else ' (ước lượng)'}, {len(T)} tiếng, {len(R)} cụm đọc, đoạn: " + ' '.join(f'{a}@{b:.0f}' for a, b in doan))
    if co:
        S, cu, ch = [], [], None   # phụ đề ngắt theo câu, câu dài ngắt ở dấu phẩy
        W = [(re.sub(r'\*', '', w), a, b) for q in C for w, a, b in q['tu']]
        for i, (w, a, b) in enumerate(W):
            cu.append((w, a, b)); n = len(' '.join(x[0] for x in cu)); het = re.search(r'[.!?…]["”]?$', w); phay = re.search(r'[,;:]$', w); sau = 0
            for x in W[i + 1:]:
                sau += len(x[0]) + 1
                if re.search(r'[,.!?:;…]["”]?$', x[0]): break
            if het and (n >= 16 or i + 1 == len(W) or n + sau > 72) or phay and n + sau > 72 or n + (len(W[i + 1][0]) if i + 1 < len(W) else 0) > 78: S.append([cu[0][1], b, ' '.join(x[0] for x in cu)]); cu = []
        if cu: S.append([cu[0][1], cu[-1][2], ' '.join(x[0] for x in cu)])
        i = 1
        while i < len(S):   # phụ đề quá ngắn thì nhập vào câu trước
            if (S[i][1] - S[i][0] < .8 or S[i - 1][1] - S[i - 1][0] < .6) and len(S[i - 1][2]) + len(S[i][2]) < 88: S[i - 1][1] = S[i][1]; S[i - 1][2] += ' ' + S[i][2]; del S[i]
            else: i += 1
        for a, b in zip(S, S[1:]): a[1] = min(b[0] - .02, max(a[1] + .25, a[0] + .9))
        if S: S[-1][1] = min(dai, S[-1][1] + .8)
        def dong(s):
            if len(s) <= 42: return s
            w = s.split(); k = min(range(1, len(w)), key=lambda k: abs(len(' '.join(w[:k])) - len(' '.join(w[k:])))); return ' '.join(w[:k]) + '\n' + ' '.join(w[k:])
        (thu / 'phu-de.srt').write_text('\n'.join(f'{i}\n{giay_srt(a)} --> {giay_srt(b)}\n{dong(s)}\n' for i, (a, b, s) in enumerate(S, 1)), 'utf8')
        ht = D['hashtag'].split(); tk = [k.strip() for k in D['tukhoa'].split(',')]
        seo = {'tap': tap, 'kenh': 'Bi Đến Rồi', 'handle': '@bidenroi', 'tieu_de': D['tieude'], 'mo_ta': D['mota'].replace('\\n', '\n') + '\n\n' + 'Mỗi tập, thị trấn của Bi có một luật lạ. Đăng ký kênh Bi Đến Rồi để xem luật lạ tiếp theo nhé!\n\nGiọng đọc trong phim là giọng AI. Hình khối 3D, nhạc và tiếng động do kênh tự làm bằng mã.\n\n' + ' '.join(ht), 'tu_khoa': tk, 'hashtag': ht, 'the_youtube': tk, 'ngon_ngu': 'vi', 'ngon_ngu_tieng': 'vi', 'danh_muc': {'id': 1, 'ten': 'Phim và hoạt hình'}, 'dinh_dang': 'YouTube Shorts dọc 9:16', 'do_phan_giai': '1080x1920', 'dai_giay': round(dai, 1), 'phu_de': 'phu-de.srt', 'thumbnail': 'thumbnail.jpg', 'noi_dung_ai': True, 'danh_cho_tre_em': False, 'ghi_chu': 'Chủ kênh chọn: nội dung không dành cho trẻ em. Bật nhãn nội dung AI.', 'binh_luan_ghim': D.get('ghim', ''), 'cau_hoi': D.get('ghim', '')}
        if len(seo['tieu_de']) > 100: raise SystemExit('tiêu đề dài quá 100 ký tự')
        (thu / 'seo.json').write_text(json.dumps(seo, ensure_ascii=False, indent=1) + '\n', 'utf8')
if __name__ == '__main__': main(*sys.argv[1:])
