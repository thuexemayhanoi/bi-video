"""Dịch kịch bản phim dài khung ngang 16:9 thành bảng dựng.   python3 xuong/dai/dich.py phim-dai/phim-051 <thư mục tạm>
Chưa có giọng: ra loi.json và phim.json với giờ ước lượng. Có giong.flac + giong.json: canh theo giọng thật, ra phu-de.srt và seo.json.
Cú pháp: xuong/dai/README.md"""
import sys, re, json, math, pathlib, importlib.util
G = pathlib.Path(__file__).resolve().parents[2]; _s = importlib.util.spec_from_file_location('dich_ngan', G / 'xuong/dich.py'); S = importlib.util.module_from_spec(_s); _s.loader.exec_module(S)
DM = {m['ma']: m for f in ('danh-muc.json', 'danh-muc-dai.json') for m in json.loads((G / 'tai-san' / f).read_text('utf8'))}
DTAC = set(re.findall(r"^'([^']+)'", (G / 'tai-san/kho/dai/dong-tac.js').read_text('utf8'), re.M))
for m, d in DM.items():
    k = m[:2]
    if k in ('NV', 'TP') and int(m[2:]) >= (80 if k == 'NV' else 1) and d.get('lo'): S.VAI[m] = d['ten']
    elif k == 'BC' and d.get('lo'): S.SET[m] = d['ten']
    elif k in ('DC', 'DO'): S.DV.add(m)
    elif k == 'SV': S.CV.add(m)
    elif k == 'BK' and d['ten'] in DTAC: S.DIEN[m] = d['ten']
VAI_NOI = json.loads((G / 'xuong/dai/giong-vai.json').read_text('utf8'))['vai']
Loi = S.Loi; am = S.am; sach = S.sach; FPS = 30
CHO = {1: [(0, 0)], 2: [(-.62, 0), (.62, 0)], 3: [(-1.05, .05), (0, -.15), (1.05, .05)], 4: [(-1.55, 0), (-.52, .15), (.52, .15), (1.55, 0)], 5: [(-1.95, -.1), (-.98, .15), (0, -.2), (.98, .15), (1.95, -.1)]}
NENMOI = json.loads((G / 'xuong/dai/nen-canh.json').read_text('utf8'))['nen']
NENCU = {d['ten'].split('Tiếng nền: ')[1]: m for m, d in DM.items() if d['ten'].startswith('Tiếng nền: ')}
NGHI = (.36, .42)   # khoảng thở sau một khối kể, sau một câu thoại
NHAC = {'mo': 'NH001', 'ket': 'NH008'}
def doi(v): return DM[v]['ten'] if isinstance(v, str) and re.fullmatch(r'(DC|DO|SV|NV|TP)\d+', v) else v
def mon(tk):
    m = re.match(r'^(HU|NL|BK)(\d+)(?:\(([^)]*)\))?(.*)$', tk)
    if m and not (m[1] == 'BK' and m[1] + m[2] in S.DIEN):
        ma = m[1] + m[2]
        if ma not in DM: raise Loi(f'không có {ma}')
        con = m[4]; o = {'loai': 'hieu', 'ten': DM[ma]['ten'], 'ma': ma, 'f': []}
        if m[3] and '>' in m[3]: o['u0'], o['u1'] = map(float, m[3].split('>'))
        elif m[3]: o['lap'] = int(m[3])
        v = re.search(r'@(-?[\d.]+)?(?:,(-?[\d.]+))?(?:,(-?[\d.]+))?', con)
        if v: o['x'], o['z'], o['r'] = (float(v[i]) if v[i] else 0. for i in (1, 2, 3))
        else: o['x'] = o['z'] = o['r'] = 0.
        for k, n in ((r'\*([\d.]+)', 'k'), (r'/(-?[\d.]+)', 'y')):
            q = re.search(k, con)
            if q: o[n] = float(q[1])
        if '^kn' in con: o['kn'] = True
        if '^phu' in con: o['phu'] = 1
        o['ep'] = '^nguoi' in con; return o
    if re.match(r'^(DC|DO)\d+', tk): tk = '=' + tk
    elif re.match(r'^SV\d+', tk): tk = '%' + tk
    o = S.mon(tk); o['ten'] = doi(o['ten'])
    for p in o['f']: p[1] = doi(p[1])
    return o
def doc(f, dong=None):
    D, C, doan, nhac, cu, cs = {}, [], 'mo', None, None, 0; dau = not dong; LOI = []
    for n, l in enumerate(dong or pathlib.Path(f).read_text('utf8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('//'): continue
        if dau and re.match(r'^[a-z_]+:', l): k, v = l.split(':', 1); D[k] = v.strip(); continue
        dau = False
        if l.startswith('=='):
            q = {'doan': doan, 'nhac': nhac, 'the': None, 'dong': n, 'giu': 2.5, 'loi': '', 'vai': None, 'tieng': [], 'chu2': None, 'phu': []}
            if l.startswith('==!'): t = l[3:].strip().split('/'); q['the'] = {'kieu': 'ten', 'o': {'neu': t[0].strip(), 'thi': t[1].strip()}}; q['giu'] = 3.6; q['muon'] = 'truoc'
            else: cs += 1; q['the'] = {'kieu': 'chuong', 'o': {'so': cs, 'ten': l[2:].strip()}}; q['muon'] = 'sau'; q['tieng'] = [['NH002', 0., 2.]]
            C.append(q); continue
        if l.startswith('#'): p = l[1:].split(); doan = p[0]; nhac = p[1] if len(p) > 1 else None; continue
        try:
            a, b, c, *d = [s.strip() for s in l.split('|')] + ['', '']; q = {'doan': doan, 'nhac': nhac, 'phu': [], 'dong': n, 'may': {'kieu': 'trung'}, 'chu2': None, 'giu': 0., 'tieng': [], 'the': None, 'vai': None}; tuong = False
            for t in a.split():
                if t[0] == '*': q['phu'].append(t[1:]); continue
                if t.startswith('vong'): q['may']['vong'] = float(t[4:] or 30); continue
                if t.startswith('lech'): q['lech'] = float(t[4:]); continue
                if t.startswith('nen='): q['nen'] = t[4:]; continue
                if t in ('lia', 'xoay'): q['may']['bay'] = {'lia': 'Máy bay lướt toàn cảnh', 'xoay': 'Máy xoay vòng lúc cao trào'}[t]; continue
                k = re.match(r'^(rong|trung|can|gan|thap|cao|xa|nghieng)(\d*)([-+<>!]*)$', t)
                if k: q['may'].update({'kieu': 'can', 'gan': 1} if k[1] == 'gan' else {'kieu': k[1]}); q['may']['dich'] = [int(x) - 1 for x in k[2]]; q['di2'] = k[3]; continue
                s, *z = t.split('~'); g = s.split(':')[0]
                if g not in S.SET: raise Loi(f'bối cảnh hoặc góc máy lạ: {t}')
                nha = g in S.NHA and s != 'NX:hoa'; moi = g[:2] == 'BC' and g[2:].isdigit()
                cu = {'canh': S.SET[g] + (f' – {S.BIEN[s]}' if ':' in s else ''), 'ma': g, 'troi': S.TROI.get(z[0]) if z and not nha else None, 'den': S.DEN.get({'bao': 'toi', 'mua': 'toi', 'dem': 'toi', 'sao': 'toi'}.get(z[0], z[0]) if nha else z[0]) if z else None}
            q.update({k: v for k, v in cu.items() if v}); L_ = re.findall(r'"[^"]+"[^\s]*|\S+', b); q['phu'] += [t[1:] for t in L_ if t[0] == '*']; q['mon'] = [mon(t) for t in L_ if t[0] != '*']
            if any(p not in S.PHU for p in q['phu']): raise Loi('hiệu ứng khung cảnh lạ ' + str(q['phu']))
            for t in re.findall(r'~([A-Z]{2}\d+)(?:@([\d.]+))?(?::(-?\d+))?', c): q['tieng'].append([t[0], S.so(t[1]), S.so(t[2])])
            m = re.search(r'\[\[(\w+):([^\]]*)\]\]', c)
            if m:
                t = [x.strip() for x in m[2].split('/')]
                if m[1] == 'so':
                    if len(t) != 4 or not t[3].startswith('Nguồn'): raise Loi('thẻ số cần tên/số/nghĩa/Nguồn: …')
                    q['the'] = {'kieu': 'so', 'o': dict(zip(('ten', 'so', 'phu', 'nguon'), t))}; q.setdefault('lech', .21)
                elif m[1] == 'nhac': q['the'] = {'kieu': 'nhac', 'o': {'chu': m[2]}}
                elif m[1] == 'nhan': q['the'] = {'kieu': 'nhan', 'o': {'chu': m[2]}}
                elif m[1] == 'ngay': q['the'] = {'kieu': 'ngay', 'o': {'ngay': m[2]}}
                elif m[1] == 'ket': q['the'] = {'kieu': 'ket', 'o': {'ds': m[2]}}
                else: raise Loi('thẻ lạ ' + m[1])
                c = c.replace(m[0], '')
            m = re.search(r'!!(.+?)\s*(?=$|~|\+\d*\.?\d+s)', c); q['chu2'] = m[1].strip() if m else None
            g = re.search(r'\+(\d*\.?\d+)s', c); q['giu'] = float(g[1]) if g else 0.
            c = re.sub(r'\s+', ' ', re.sub(r'!!.+?(?=$|~|\+\d*\.?\d+s)|~[A-Z]{2}\d+(@[\d.]+)?(:-?\d+)?|\+\d*\.?\d+s', '', c)).strip()
            m = re.match(r'^\{(\w+)\}\s*(.+)$', c)
            if m:
                q['vai'] = m[1]; c = m[2]
                if m[1] not in VAI_NOI: raise Loi('chưa có giọng cho vai ' + m[1])
            q['loi'] = c
            if not c and not q['giu']: q['giu'] = 2.
            C.append(q)
        except (Loi, KeyError, ValueError, TypeError) as e: LOI.append(f'dòng {n}: {type(e).__name__} {e}\n  {l[:150]}')
    if LOI: raise SystemExit('\n'.join(LOI))
    for i, q in enumerate(C):   # thẻ tên phim, thẻ chương: mượn cảnh bên cạnh làm nền
        if q.get('muon'):
            r = C[i - 1] if q['muon'] == 'truoc' else C[i + 1]; q['muon_dong'] = r['dong']; q.update(json.loads(json.dumps({k: r[k] for k in ('canh', 'ma', 'troi', 'den', 'mon', 'nen') if k in r}))); q['phu'] = [p for p in r['phu'] if p not in ('rung',)]; q['may'] = {'kieu': 'rong', 'dich': []}
            if q['muon'] == 'sau': q['nhac'] = C[i + 1]['nhac']; q['doan'] = C[i + 1]['doan']; q['mon'] = [o for o in q['mon'] if o['loai'] != 'chu']
    for q in C:
        if 'nen' not in q and q.get('ma') in S.SET: q['nen'] = NENCU.get(S.SET[q['ma']]) or NENMOI.get(q['ma'])
        co = any(o['loai'] == 'nv' for o in q['mon'])
        for o in q['mon']:
            if o['loai'] == 'hieu' and o['ma'][:2] == 'HU' and co and not o.pop('ep', 0): o['kn'] = True
            o.pop('ep', 0)
        tu = [o for o in q['mon'] if 'x' not in o]; P = CHO.get(len(tu)) or [(-2.2 + 4.4 * i / max(1, len(tu) - 1), -.4 if i % 2 else .15) for i in range(len(tu))]
        for o, (x, z) in zip(tu, P): o['x'], o['z'] = x, z
        for o in q['mon']:
            if o.get('r') is None: o['r'] = round(-o['x'] * 14, 1) if o['loai'] not in ('chu', 'hieu') else 0
        if q['vai']:   # người đang nói thì há miệng nói, người khác quay sang nhìn
            v = VAI_NOI[q['vai']].get('ma', [q['vai']]); q['noi'] = next((i for i, o in enumerate(q['mon']) if o['loai'] in ('nv', 'con') and (o.get('ma') in v or any(o['ten'].startswith(x) for x in VAI_NOI[q['vai']].get('ten', [])))), None)
            if q['noi'] is None: q['noi'] = next((i for i, o in enumerate(q['mon']) if o['loai'] == 'nv' and not o.get('phu')), None)
            if q['noi'] is not None and q['mon'][q['noi']]['loai'] == 'nv': q['mon'][q['noi']].setdefault('d', 'nói chuyện')
        S.gian([o for o in q['mon'] if o['loai'] != 'hieu'])
    return D, C
def khoi(C):
    """khối đọc: người kể gộp câu liền nhau; lời thoại đứng riêng; cảnh lặng không đọc"""
    R, i = [], 0
    while i < len(C):
        if not C[i]['loi']: R.append((None, [i])); i += 1; continue
        if C[i]['vai']: R.append((C[i]['vai'], [i])); i += 1; continue
        j = i
        while j < len(C) and C[j]['loi'] and not C[j]['vai']: j += 1
        R += [('', [i + k for k in a]) for a in S.cum(C[i:j])]; i = j
    return R
def canh_giong(C, R, d):
    import numpy as np, soundfile as sf
    x, sr = sf.read(d / 'giong.flac', dtype='float32'); x = x.mean(1) if x.ndim > 1 else x; M = json.loads((d / 'giong.json').read_text('utf8')); h = sr // 100; noi = [r for r in R if r[0] is not None]
    if len(M) != len(noi): raise SystemExit(f'giọng có {len(M)} khối, kịch bản có {len(noi)} khối: đọc lại giọng')
    t, dat, it = .15, [], iter(M)
    for v, a in R:
        if v is None: C[a[0]]['bd'] = t; C[a[0]]['tu'] = []; t += C[a[0]]['giu']; continue
        m = next(it); y = x[int(m['bat_dau'] * sr):int(m['ket_thuc'] * sr)]; n = len(y) // h; e = 20 * np.log10(np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6); im = e < e.max() - 26; P, i = [], 0
        while i < n:
            j = i
            while j < n and im[j] == im[i]: j += 1
            if im[i] and j - i >= 5 and i > 8 and j < n - 6: P.append((i / 100, j / 100))
            i = j
        W = [w for k in a for w in sach(C[k]['loi']).split() if am(w)]; dai = n / 100; moc = [(0, 0., 0.)]; dung = []
        for k in [i + 1 for i, w in enumerate(W[:-1]) if re.search(r'[,.!?:;…]["”]?$', w)]:
            du = k / len(W) * dai; u = [p for p in P if p not in dung and p[0] > moc[-1][2] and abs((p[0] + p[1]) / 2 - du) < .75]
            if u: p = max(u, key=lambda p: (p[1] - p[0]) * 1.5 - .3 * abs((p[0] + p[1]) / 2 - du)); dung.append(p); moc.append((k, p[0], p[1]))
        K = moc + [(len(W), dai, dai)]; bd = [0.] * (len(W) + 1); kt = [0.] * (len(W) + 1)
        for (k0, _, s0), (k1, e1, _) in zip(K, K[1:]):
            for i in range(k0, k1): bd[i] = s0 + (e1 - s0) * (i - k0) / (k1 - k0); kt[i] = s0 + (e1 - s0) * (i + 1 - k0) / (k1 - k0)
        i = 0; dat.append((round(t, 3), m['bat_dau'], m['ket_thuc']))
        for k in a:
            w = [q for q in C[k]['loi'].split() if am(q)]; C[k]['tu'] = [(q, t + bd[i + j], t + kt[i + j]) for j, q in enumerate(w)]; C[k]['bd'] = C[k]['tu'][0][1]; i += len(w)
        t += dai + (NGHI[1] if v else NGHI[0]) + C[a[-1]]['giu']
    return dat, t
def uoc(C, R):
    t = .15
    for v, a in R:
        if v is None: C[a[0]]['bd'] = t; C[a[0]]['tu'] = []; t += C[a[0]]['giu']; continue
        for k in a:
            w = [q for q in C[k]['loi'].split() if am(q)]; s = .202 if v else .186; C[k]['tu'] = [(q, t + j * s, t + (j + 1) * s) for j, q in enumerate(w)]; C[k]['bd'] = t; t += len(w) * s + .1 * len(re.findall(r'[,.!?]', C[k]['loi']))
        t += (NGHI[1] if v else NGHI[0]) + C[a[-1]]['giu']
    return [], t
def phu_de(C, dai):
    R = []
    for q in C:
        g, dam = [], False
        for w, a, b in q['tu']:
            mo, dong = w.count('*') and w.strip('"“(').startswith('*'), w.count('*') and re.search(r'\*[,.!?:;…"”]*$', w); do = dam or mo or '*' in w; dam = (dam or mo) and not dong; s = w.replace('*', '')
            g.append([re.sub(r'[,.:;…"“”]+', '', s), int(bool(do)), a, b, bool(re.search(r'[,.!?:;…]["”]?$', s)), bool(re.search(r'[.!?…]["”]?$', s))])
        i = 0
        while i < len(g):
            n = 0; ky = 0
            while i + n < len(g) and n < 8 and ky + len(g[i + n][0]) <= 34:
                ky += len(g[i + n][0]) + 1; n += 1
                if g[i + n - 1][5] or (g[i + n - 1][4] and ky >= 14): break
            n = max(1, n); con = len(g) - i - n
            if con == 1 and n >= 4 and not g[i + n - 1][4]: n -= 1
            k = g[i:i + n]; R.append({'t': round(k[0][2] - .02, 3), 'd': round(k[-1][3] - k[0][2], 3), 'chu': [[a[0], a[1]] for a in k], 'v': 1 if q['vai'] else 0}); i += n
    for a, b in zip(R, R[1:]): a['het'] = round(min(b['t'], a['t'] + a['d'] + .5), 3)
    if R: R[-1]['het'] = round(min(dai, R[-1]['t'] + R[-1]['d'] + .5), 3)
    return R
def tach(q, i, het):
    """cảnh dài thì đổi góc máy ở chỗ ngắt câu"""
    t0, T = q['t'], het - q['t']; moc = [t0]
    if T > 5.4 and not q['may'].get('bay') and not (q['the'] and q['the']['kieu'] in ('chuong', 'ten', 'ket')):
        n = max(2, round(T / 4.1)); cat = [q['tu'][k + 1][1] - .05 for k in range(len(q['tu']) - 1) if re.search(r'[,.!?:;…]["”*]*$', q['tu'][k][0])] or [w[1] for w in q['tu'][3:-3]]
        for k in range(1, n):
            m = t0 + T * k / n; u = [c for c in cat if c - moc[-1] > 2.0 and het - c > 1.8]
            if u: c = min(u, key=lambda c: abs(c - m)); (moc.append(c) if abs(c - m) < T / n * .8 else None)
            elif not q['tu'] and T > 6: moc.append(m)
    nv = [k for k, o in enumerate(q['mon']) if o['loai'] == 'nv' and not o.get('phu')]; nv = [k for k in nv if not re.search(r'nhóm|đám đông|Đại quân|Một trăm|Hội đồng', q['mon'][k]['ten'])] or nv; k0 = q['may']['kieu']; R = []
    for j, a in enumerate(moc):
        m = dict(q['may'])
        if j:
            m.pop('vong', None); m['dich'] = []
            if nv: ai = q['noi'] if q.get('noi') in nv and j % 2 else nv[(i + j) % len(nv)]; m['kieu'], m['dich'] = (('can', [ai]) if k0 != 'can' else ('trung', [])) if j % 2 else (('trung', []) if k0 != 'trung' else ('thap', []))
            else: m['kieu'] = ('trung', 'can')[(j - 1) % 2] if q['may'].get('gan') else ('thap', 'rong', 'trung')[(j - 1) % 3] if k0 != 'thap' else ('trung', 'rong')[(j - 1) % 2]
            if m['kieu'] == 'can': m['gan'] = 1  # con vật, đồ vật cũng được cận
        R.append((a, m))
    return R
def main(thu, tam=None):
    thu = pathlib.Path(thu); tam = pathlib.Path(tam or thu); tam.mkdir(parents=True, exist_ok=True); D, C = doc(thu / 'kich-ban.txt'); R = khoi(C); so = int(D['phim'])
    (tam / 'loi.json').write_text(json.dumps([{'vai': v, 'chu': ' '.join(sach(C[k]['loi']) for k in a)} for v, a in R if v is not None], ensure_ascii=False, indent=0), 'utf8')
    co = (tam / 'giong.json').exists() and '--uoc' not in sys.argv; dat, het = canh_giong(C, R, tam) if co else uoc(C, R); dai = math.ceil((het + .3) * 15) / 15
    for i, q in enumerate(C): q['t'] = 0. if i == 0 else round(max(0, q['bd'] - (.07 if q['tu'] else 0)) * 15) / 15
    Q, chu_de = [], next((m for m, d in DM.items() if m[:2] == 'NH' and d['phim'] == so), 'NH001')
    for i, q in enumerate(C):
        b = C[i + 1]['t'] if i + 1 < len(C) else dai; q['giay'] = round(b - q['t'], 4); k = q.pop('di2', '') or ''; rung = 1 if '!' in k or 'rung' in q['phu'] else 0; mv = {'+': 'vao', '-': 'ra', '<': 'trai', '>': 'phai'}.get(k[:1]); P = tach(q, i, b)
        for j, (a, m) in enumerate(P):
            a = round(a * 15) / 15; z = round((P[j + 1][0] if j + 1 < len(P) else b) * 15) / 15; e = {x: q[x] for x in ('canh', 'troi', 'den', 'mon', 'phu', 'lech') if x in q}
            if q['the'] and q['the']['kieu'] == 'so' and j: e.pop('lech', 0) if a - q['t'] > 5 else None
            e.update(ngang=1, may=m, t=round(a, 4), khung=int(round((z - a) * 30)), giay=round(z - a, 4), t0=round(a - q['t'], 4), dai=q['giay'], dong=q['dong'], di=[(mv if j == 0 else None) or ('vao', 'ra', 'phai', 'vao', 'trai')[len(Q) % 5] if not m.get('bay') else 'dung', rung if j == 0 else 0], loi=q['loi'][:60])
            if e['khung'] > 0: Q.append(e)
    chu = phu_de(C, dai); NH = [{'chu': q['chu2'], 't': round(q['t'] + .1, 3), 'd': round(min(2.2, q['giay'] - .08), 3), 'g': (-.05, .04, -.03)[i % 3], 'm': ('#ffe14a', '#ff4a3d', '#7df0ff')[i % 3]} for i, q in enumerate(C) if q['chu2']]
    THE = [dict(q['the'], t=round(q['t'] + (0 if q['the']['kieu'] in ('chuong', 'ten', 'ket') else .15), 3), d=round(q['giay'] if q['the']['kieu'] in ('chuong', 'ten', 'ket') else min(q['giay'] - .15, {'so': 6.5, 'ngay': 9}.get(q['the']['kieu'], 4)), 3)) for q in C if q['the']]; doan = []
    for q in C:
        n = q['nhac'] or NHAC.get(q['doan']) or chu_de
        if q['the'] and q['the']['kieu'] == 'ket': n = 'NH008'
        if n not in DM: raise SystemExit('không có bài nhạc ' + n)
        if not doan or doan[-1][0] != n: doan.append([n, q['t']])
    nen = []
    for q in C:
        k = q.get('nen')
        if nen and nen[-1][0] == k and nen[-1][3] == q.get('ma') and abs(nen[-1][2] - q['t']) < .1: nen[-1][2] = q['t'] + q['giay']
        elif k: nen.append([k, q['t'], q['t'] + q['giay'], q.get('ma')])
    T = S.tieng(C, so * 7 % 100 + 1); CH = [(q['t'], q['the']['o']['ten']) for q in C if q['the'] and q['the']['kieu'] == 'chuong']
    bi = int(D.get('bia_dong', 0)); bk = next((k for k, e in enumerate(Q) if e['dong'] == bi), next((k for k, e in enumerate(Q) if D.get('bia_canh') and D['bia_canh'] in e['loi']), 0)); bia = {'canh': bk, 'dong': D['bia'].split('/'), 'luc': float(D.get('bia_luc', .5)), 'lech': float(D.get('bia_lech', .2)), 'gan': float(D.get('bia_gan', 1)), 'nang': float(D.get('bia_nang', 0)), 'goc': D.get('bia_goc', 'NẾU… THÌ')}
    if D.get('bia_khung'): e = doc('bia_khung', [D['bia_khung'] + ' | | +3s'])[1][0]; bia['q'] = {x: e[x] for x in ('canh', 'troi', 'den', 'mon', 'phu', 'may') if x in e} | dict(ngang=1, giay=3., t0=0., dai=3.)
    ra = {'phim': so, 'ten': D['ten'], 'dai': dai, 'canh': Q, 'chu': chu, 'nhan': NH, 'the': THE, 'tieng': T, 'doan': doan, 'nen': nen, 'giong': dat, 'bia': bia}
    (tam / 'phim.json').write_text(json.dumps(ra, ensure_ascii=False), 'utf8')
    c = sum(am(q['loi']) for q in C); print(f"phim {so} {D['ten']}: {len(C)} dòng, {len(Q)} cảnh quay, {c} chữ, {sum(bool(q['vai']) for q in C)} câu thoại, {int(dai // 60)}:{dai % 60:04.1f}{'' if co else ' (ước lượng)'}, {len(T)} tiếng, chương " + ' '.join(f'{int(t // 60)}:{int(t % 60):02}' for t, _ in CH))
    if not co: return
    U, cu = [], []; W = [(w.replace('*', ''), a, b, k) for k, q in enumerate(C) for w, a, b in q['tu']]
    for i, (w, a, b, k) in enumerate(W):
        cu.append((w, a, b)); n = len(' '.join(x[0] for x in cu)); het = re.search(r'[.!?…]["”]?$', w); phay = re.search(r'[,;:]$', w); sau = 0; doi_ = i + 1 < len(W) and W[i + 1][3] != k and (C[k]['vai'] or C[W[i + 1][3]]['vai'])
        for x in W[i + 1:]:
            sau += len(x[0]) + 1
            if re.search(r'[,.!?:;…]["”]?$', x[0]): break
        if doi_ or het and (n >= 16 or i + 1 == len(W) or n + sau > 72) or phay and n + sau > 72 or n + (len(W[i + 1][0]) if i + 1 < len(W) else 0) > 78: U.append([cu[0][1], b, ' '.join(x[0] for x in cu), k]); cu = []
    if cu: U.append([cu[0][1], cu[-1][2], ' '.join(x[0] for x in cu), 0])
    i = 1
    while i < len(U):
        if (U[i][1] - U[i][0] < .8 or U[i - 1][1] - U[i - 1][0] < .6) and len(U[i - 1][2]) + len(U[i][2]) < 80 and U[i][0] - U[i - 1][1] < .6: U[i - 1][1] = U[i][1]; U[i - 1][2] += ' ' + U[i][2]; del U[i]
        else: i += 1
    for a, b in zip(U, U[1:]): a[1] = min(b[0] - .02, max(a[1] + .25, a[0] + .9))
    U[-1][1] = min(dai, U[-1][1] + .8)
    def dong(s):
        if len(s) <= 42: return s
        w = s.split(); k = min(range(1, len(w)), key=lambda k: abs(len(' '.join(w[:k])) - len(' '.join(w[k:])))); return ' '.join(w[:k]) + '\n' + ' '.join(w[k:])
    (thu / 'phu-de.srt').write_text('\n'.join(f'{i}\n{S.giay_srt(a)} --> {S.giay_srt(b)}\n{dong(s)}\n' for i, (a, b, s, _) in enumerate(U, 1)), 'utf8')
    ht = D['hashtag'].split(); tk = [k.strip() for k in D['tukhoa'].split(',')]; ch = [(0, 'Mở đầu')] + CH; gio = lambda t: f'{int(t // 60)}:{int(t % 60):02}'
    mota = D['mota'].replace('\\n', '\n') + '\n\nCác chương trong phim\n' + '\n'.join(f'{gio(t)} {n.capitalize() if n.isupper() else n}' for t, n in ch) + (('\n\nNguồn của các con số trong phim\n' + '\n'.join('- ' + x for x in dict.fromkeys(q['the']['o']['ten'] + ': ' + q['the']['o']['so'] + '. ' + q['the']['o']['nguon'] for q in C if q['the'] and q['the']['kieu'] == 'so'))) if any(q['the'] and q['the']['kieu'] == 'so' for q in C) else '') + '\n\nĐăng ký kênh Bi Đến Rồi để xem phim dài mới: https://www.youtube.com/@bidenroi\n\nNhân vật và câu chuyện là tưởng tượng. Giọng trong phim là giọng AI. Hình khối 3D, nhạc và tiếng động do kênh tự làm bằng mã. Đừng làm theo các cảnh trong phim ở nhà nhé.\n\n' + ' '.join(ht)
    seo = {'phim': so, 'kenh': 'Bi Đến Rồi', 'handle': '@bidenroi', 'tieu_de': D['tieude'], 'mo_ta': mota, 'tu_khoa': tk, 'hashtag': ht, 'the_youtube': tk, 'chuong': [{'t': gio(t), 'ten': n} for t, n in ch], 'ngon_ngu': 'vi', 'ngon_ngu_tieng': 'vi', 'danh_muc': {'id': 1, 'ten': 'Phim và hoạt hình'}, 'dinh_dang': 'YouTube video dài ngang 16:9', 'do_phan_giai': '1920x1080', 'dai_giay': round(dai, 1), 'phu_de': 'phu-de.srt', 'thumbnail': 'thumbnail.jpg', 'noi_dung_ai': True, 'danh_cho_tre_em': False, 'man_hinh_ket_thuc': ['Nút đăng ký', 'Video phù hợp nhất với người xem', 'Danh sách phát phim dài'], 'man_hinh_ket_tu_giay': next((round(q['t'], 1) for q in C if q['the'] and q['the']['kieu'] == 'ket'), None), 'binh_luan_ghim': D.get('ghim', ''), 'ghi_chu': 'Không dành cho trẻ em (chủ kênh chọn). Bật nhãn nội dung AI khi đăng.'}
    if len(seo['tieu_de']) > 100: raise SystemExit('tiêu đề dài quá 100 ký tự')
    if len(mota) > 4900: raise SystemExit('mô tả dài quá 4.900 ký tự')
    (thu / 'seo.json').write_text(json.dumps(seo, ensure_ascii=False, indent=1) + '\n', 'utf8')
if __name__ == '__main__': main(*[a for a in sys.argv[1:] if a[:2] != '--'])
