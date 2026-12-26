"""Âm thanh phim "Ngủ gật là bay": nhạc lofi ru ngủ tự sáng tác (88 nhịp/phút, Sol trưởng) viết khớp từng cảnh, cộng tiếng nhỏ theo hành động.
    python3 am.py <thư mục ra>     (giọng Bi lấy ở giong/)
       ra: nhac.wav, tieng.wav, giong.wav, nen.wav (nhạc + tiếng), phim.wav (đủ)"""
import sys, json, pathlib, numpy as np, soundfile as sf
G = pathlib.Path(__file__).resolve().parent; KHO = G.parent.parent / 'tai-san/am/cong-cu'; sys.path.insert(0, str(KHO))
from ban import *; import nhac as N, hieu as H, tim, nen
import importlib.util; _s = importlib.util.spec_from_file_location('la', KHO / 'lam-am.py'); LA = importlib.util.module_from_spec(_s); _s.loader.exec_module(LA)
D = json.loads((G / 'dung.json').read_text('utf8')); MOC, CAT, t = {}, {}, 0.   # MOC: gốc giờ của cảnh như lúc quay (tính cả khung bỏ đầu); CAT: lúc cảnh hiện ra
for c in D['canh']: CAT[c['canh']] = t; MOC[c['canh']] = t - c['bo'] / 30; t += c['giu'] / 30
DAI = t; B = 60 / 88
# ---------- nhạc cụ riêng của phim ----------
def rhodes(f, d):
    """đàn phím điện mềm: điều tần nhẹ, ngân lắc hai bên"""
    L = min(d + 1.0, 4.5); t = T(L); m = np.exp(-t * 3.2); y = np.sin(PI2 * f * t + (1.1 * m + .16) * np.sin(PI2 * f * t)) + .22 * m ** 2 * np.sin(PI2 * f * 7 * t + .3) * (f < 700) + .20 * np.sin(PI2 * 2 * f * t) * m
    e = np.exp(-t * 1.05) * np.interp(t, [0, .006, d, L], [0, 1, 1, 0]); return loc(y * e, 60, 5200, 1) * .30
def tram(f, d): L = d + .12; t = T(L); return (np.sin(PI2 * f * t) + .18 * np.sin(PI2 * 2 * f * t)) * np.interp(t, [0, .015, d * .8, L], [0, 1, .75, 0]) * .55
def hop_nhac(f, d): y = gloc(f, 1.5) * .40; z = gloc(f * 2, .6) * .05; y[:len(z)] += z; return y
def but(f, d): return dayBat(f, .5, .35, .28) * .8
HOP = [('G3', 'B3', 'D4', 'F#4', 'G2'), ('E3', 'G3', 'B3', 'D4', 'E2'), ('A3', 'C4', 'E4', 'G4', 'A2'), ('D3', 'C4', 'E4', 'F#4', 'D2')]
DIEU = ['B5/.5 D6/.5 -/.5 A5/.5 B5/1 G5/1', 'E5/.5 G5/.5 -/.5 A5/.5 B5/2', 'C6/.5 B5/.5 -/.5 A5/.5 E5/1 G5/1', 'A5/1.5 F#5/.5 A5/2', 'G5/.5 B5/.5 -/.5 D6/.5 E6/1 D6/1', 'B5/.5 A5/.5 -/.5 G5/.5 E5/2', 'A5/.5 C6/.5 -/.5 E6/.5 D6/1 C6/1', 'B5/.5 A5/.5 F#5/.5 D5/.5 G5/2']
def nhac():
    x = trong(DAI + 3); r = R(12); lac = .16
    def g(b): k = b % 1; return (b - k + (k * (1 + lac) if k <= .5 else .5 * (1 + lac) + (k - .5) * (1 - lac))) * B
    def no(nc, f, b, d, a, p=0.): dat(x, nc(f, d * B), g(b) + r.uniform(0, .010), a * r.uniform(.86, 1), p)
    hz = N.hz; tb = MOC['veo']; tt = MOC['tinh']; nb = int(np.ceil(DAI / B / 4))
    for i in range(nb):
        b = i * 4; t = b * B; h = HOP[i % 4]
        if t >= tt - .05: break
        dem = t >= MOC['ngap'] and t < tb                    # đoạn Bi ngáp: chỉ còn đàn phím và hộp nhạc
        cao = t >= tb - .3
        for o, a in ((0, 1.), (1.5, .62), (2.5, .5)): [no(rhodes, hz(n), b + o, 1.3 if o else 1.6, .27 * a, p) for n, p in zip(h[:4], (-.35, .3, -.1, .15))]
        no(tram, hz(h[4]), b, 1.4, .42); no(tram, hz(h[4]), b + 1.75, .4, .26); no(tram, hz(h[4]) * 1.5, b + 2.5, 1.1, .32)
        L, _ = N.doc(DIEU[i % 8])
        for q, f, d in L: no(hop_nhac, f, b + q, d, .34 if not cao else .42, .22)
        if i % 2 == 1 or cao: [no(but, hz(h[k]) * 2, b + q, .3, .26, -.4) for k, q in ((0, 1), (2, 1.5), (1, 3), (3, 3.5))]
        if i > 0 and not dem:                                # trống lofi nhẹ
            for q in (0, 2.5) if not cao else (0, 1.5, 2.5): dat(x, trongDa(56, .24, .25, 1.7) * .55, g(b + q))
            for q in (1, 3): dat(x, moc(1750, .06, [(1, 1, .025), (2.3, .5, .02)], 2, 1.2) * .22, g(b + q), 1., .12); dat(x, loc(nhieu(.14, i), 900, 5200) * tat(.14, .08) * .30, g(b + q), 1., -.05)
            for q in np.arange(0, 4, .5): dat(x, loc(nhieu(.05, int(q * 2)), 6500, 13000) * tat(.05, .03) * (.16 if q % 1 else .09), g(b + q), 1., .35)
    # lúc bay vèo: chuỗi nốt chạy lên; lúc tỉnh ngủ: băng nhạc khựng lại
    for k, n in enumerate(['G4', 'B4', 'D5', 'E5', 'G5', 'B5', 'D6', 'E6', 'G6', 'B6']): dat(x, hop_nhac(hz(n), .3) * .8, tb + k * .085, .5, k / 6 - .7)
    n = x.shape[1]; a = int((tt - .02) * SR); m = int(.42 * SR); u = np.linspace(0, 1, m); vt = a - m + np.cumsum(1 - u ** 1.6)   # kéo chậm băng rồi tắt
    for c in (0, 1): x[c, a - m:a] = np.interp(vt, np.arange(n), x[c]) * (1 - u ** 6); x[c, a:] = 0
    # đoạn kết: bát âm rơi ngơ ngác rồi hộp nhạc ru lại từ đầu
    k = MOC['ket']; [dat(x, but(hz(q), .3) * 1.1, k + .12 + i * .17, .55, -.2 + i * .15) for i, q in enumerate(['G4', 'F#4', 'F4', 'E4'])]; dat(x, tram(hz('E2'), .5), k + .63, .5)
    [dat(x, hop_nhac(hz(q), 1), k + 1.05 + o * B * .5, .46, .2) for q, o in (('B5', 0), ('D6', 1), ('A5', 3))]; [dat(x, rhodes(hz(q), 1.2), k + 1.05, .30, p) for q, p in (('G3', -.3), ('B3', .3), ('D4', 0), ('F#4', .15))]
    # màu băng cũ: rung cao độ nhẹ, bớt chói, hạt sạn rất nhỏ
    i = np.arange(n) + 26 * np.sin(PI2 * .55 * np.arange(n) / SR) + 5 * np.sin(PI2 * 5.1 * np.arange(n) / SR); x = np.vstack([np.interp(i, np.arange(n), c) for c in x]); x = vang(x, 1.5, .20)[:, :n]; x = np.vstack([loc(c, 45, 8800, 1) for c in x])
    return x[:, :int((DAI + .6) * SR)]
# ---------- tiếng nhỏ theo hành động ----------
def swish(sd=0, d=.32, f=2600): r = R(sd); return vut(d, f * .35 * r.uniform(.8, 1.2), f * r.uniform(.85, 1.2), 1.5, .45, sd) * .7
def bong_no(): return tron(.25, (giot(1250, .05, 2.6), 0, .8), (loc(nhieu(.05, 3), 1500, 9000) * tat(.05, .03) * 1.6, .012, .7))
tron = H.tron
def phong_to(d=1.0, f1=240, f2=430): t = T(d); return song(duong(d, [(0, f1), (1, f2)]) * (1 + .02 * np.sin(PI2 * 9 * t)), (1, .25, .08)) * hinh(len(t), .1, .08) * .16
def ngay_nho(d=1.): x = lay('ngáy'); return x[:, :int(d * SR)] * hinh(int(d * SR), .08, .2)[:min(int(d * SR), x.shape[1])]
def bay_len(d=.7, a=300, b=1100): t = T(d); return song(duong(d, [(0, a), (.7, b), (1, b * 1.05)]) * (1 + .02 * np.sin(PI2 * 7 * t)), (1, .18, .05)) * hinh(len(t), .05, .3) * .30
def lay(ten, db=-18.):
    """tiếng dò sẵn trong kho, đưa về cùng mức để khỏi cái to cái nhỏ"""
    y = tim.lay(ten); return y * 10 ** ((db - 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)) / 20)
def tieng():
    x = trong(DAI + 1); M = MOC
    def p(y, t, g=.5, pan=0.): dat(x, np.atleast_2d(y) if np.ndim(y) > 1 else y, t, g, pan)
    C = H.CHUNG; U = H.HU; V = H.CV
    for i, (c, g, f) in enumerate([('gat', .30, 2600), ('giang', .26, 2200), ('khieu', .28, 2800), ('chua', .24, 1900), ('datGan', .26, 3000), ('dieu', .28, 2500), ('botay', .26, 2100), ('go', .24, 3200), ('votay', .28, 2600)]): p(swish(i, .30, f), CAT[c] - .13, g, (-1) ** i * .25)
    p(bay_len(1.3, 260, 620), M['pho'] + .10, .42, .2); p(U['Phát sáng'](), M['pho'] + .05, .20)
    a = M['gat'] + .42 * 1.55; p(C['bật nảy'](), a - .03, .34); p(bay_len(.7), a, .60)
    a = M['giang'] + .80 * D['canh'][2]['giay']; p(bay_len(.45, 420, 1500), a, .60); p(swish(11, .4, 3400), a, .55)
    a = M['tran']; p(tron(.6, (trongDa(105, .3, .7, 1.8), 0, 1.), (moc(330, .3, [(1, 1, .08), (2.4, .6, .04)], 1, 1.), 0, .7)), a + .01, .85); p(H.cotket(4, .4, 60, 110), a + .10, .18); p(phong_to(.9), a + .22, .8)
    p(nen.deMen(.35, 4400), M['dem'] + .10, .16, -.5); p(nen.deMen(.35, 4600), M['dem'] + .62, .14, .5); p(swish(21, .5, 1200), M['dem'] - .15, .50); p(ngay_nho(.95), M['dem'] + .1, .34)
    for k in range(3): p(moc(240, .12, [(1, 1, .05), (2.6, .5, .03)], k, .6), M['khieu'] + .32 + k * .48, .45, .1); p(giot(620 + 60 * k, .07, 1.6), M['khieu'] + .34 + k * .48, .30, .15)
    p(phong_to(.9, 200, 520), M['chua'] + .80, 1.0); p(C['ting ý tưởng'](), M['chua'] + .62, .22)
    for k in range(5): p(lay('bước đất', -20)[:, :int(.2 * SR)], M['dat'] + .05 + k * .36, .30, -.2)
    p(H.cotket(9, .7, 45, 80), M['dat'] + .3, .13, .2); [p(chim(k % 3, 5 + k), M['datGan'] + .15 + k * .5, .30, .3) for k in range(2)]
    p(swish(31, .6, 1500), M['dieu'] + .75, .30, .2); p(tron(.6, *[(giaySotNho(k), k * .13, .7) for k in range(4)]), M['dieu'] + 1.55, .30, .1); p(C['khóc thút thít']()[:, :int(.8 * SR)] * np.linspace(1, 0, int(.8 * SR)), M['dieu'] + .02, .16)
    p(kenBuon(), M['botay'] + .55, .60)
    a = M['ngap'] + .36 * D['canh'][11]['giay']; p(phong_to(.5, 300, 700), a + 1.05, 1.); p(ngay_nho(.75), a + 1.0, .40)
    a = M['veo']; p(tron(1.3, (vut(1.15, 260, 4200, 1.3, .75), 0, 1.3), (vut(.9, 700, 7000, 2.4, .8), .1, .6)), a - .06, .80); p(trongDa(70, .3, .4, 1.8), a, .7)
    p(tron(.5, (giaySotNho(5), 0, 1.), (giaySotNho(7), .12, .9), (giot(700, .06, 2.), .10, .6)), M['go'] + .55, .42); p(U['Kẹo, quà rơi từ trời']()[:, :int(1.1 * SR)] * np.linspace(1, 0, int(1.1 * SR)), M['go'] + .62, .12)
    v = lay('vỗ tay', -15.); dv = M['tinh'] - M['votay']; m = int(dv * SR); y = np.concatenate([v, v, v], 1)[:, :m]; p(y * np.interp(np.arange(m) / SR, [0, .15, 1.4, dv - .06, dv], [.2, .75, .85, 1.25, 0]), M['votay'], .75)
    p(lay('cười', -24.)[:, :int(1.2 * SR)], M['votay'] + .15, .22); [p(song(np.full(int(.16 * SR), 220. + 40 * k), (1, .4, .2)) * hinh(int(.16 * SR), .02, .1), M['doi'] + .15 + k * .22, .05 + .015 * k) for k in range(5)]
    a = M['tinh']; p(bong_no(), a + .02, 1.0); p(C['ting ý tưởng']()[:, :int(.5 * SR)], a + .06, .0); p(kinhNgac(), a + .05, .60)
    a = M['roi']; dr = .62 * D['canh'][17]['giay']; p(song(duong(dr, [(0, 1750), (1, 420)]) * (1 + .012 * np.sin(PI2 * 11 * T(dr))), (1, .12)) * hinh(int(dr * SR), .02, .02), a, .30); p(tron(1., (trongDa(66, .5, .6, 1.7), 0, 1.1), (loc(nhieu(.6, 4), 500, 6000) * tat(.6, .35, .004) * 2, 0, .8), (giaySotNho(3), .06, .8), (giaySotNho(8), .2, .6)), a + dr, .95)
    a = M['ket']; p(C['bật nảy'](), a + .05, .22, .2); p(giot(520, .1, 1.7), a + .80, .35, .2); p(bay_len(.8, 330, 1250), a + .62 * D['canh'][18]['giay'], .55, -.3)
    return x[:, :int((DAI + .6) * SR)]
def giaySotNho(q): r = R(q); n = int(.16 * SR); return loc(r.standard_normal(n), 1600, 8000) * np.interp(np.arange(n), np.arange(0, n + 400, 400), r.uniform(0, 1, n // 400 + 2) ** 2.5) * hinh(n, .01, .06) * 1.1
def kenBuon(): return tron(1.0, *[(N.kem(N.hz(q), d) * (1 if k < 2 else 1.1), t, .55) for k, (q, t, d) in enumerate((('D4', 0, .2), ('C#4', .22, .2), ('C4', .44, .5)))])
def kinhNgac(): return tron(.5, (dayBat(988, .4, .7, .3), 0, .5), (dayBat(1319, .4, .7, .35), .05, .5), (gloc(2637, .5), .05, .25))
def nhanh(x, k):
    """đọc nhanh hơn k lần, giữ cao độ"""
    import subprocess; q = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'pipe:0', '-af', f'rubberband=tempo={k}:pitchq=quality:formant=preserved:channels=together', '-f', 'f32le', '-ar', str(SR), '-ac', '2', 'pipe:1'], input=x.T.astype(np.float32).tobytes(), stdout=subprocess.PIPE, check=True).stdout; return np.frombuffer(q, np.float32).reshape(-1, 2).T.astype(float).copy()
def giong(thu):
    x = trong(DAI + 1); L = {k: (sf.read(f'{thu}/{k}.flac')[0].T, json.load(open(f'{thu}/{k}.json'))) for k in {c['tep'] for c in D['loi']}}
    for c in D['loi']: y, m = L[c['tep']]; a, b = c.get('cat') or (m[c['i']]['bat_dau'], m[c['i']]['ket_thuc']); s = nhanh(y[:, max(0, int((a - .015) * SR)):int((b + .16) * SR)], D.get('tocdo', 1.)); k = int(.05 * SR); s[:, -k:] *= np.linspace(1, 0, k); dat2(x, s, c['t'])
    return x[:, :int((DAI + .6) * SR)]
def dat2(x, s, t): a = int(t * SR); b = min(x.shape[1], a + s.shape[1]); x[:, a:b] += s[:, :b - a]
if __name__ == '__main__':
    thu, ra = G / 'giong', pathlib.Path(sys.argv[1]); ra.mkdir(exist_ok=True, parents=True); q = lambda x, m: x * 10 ** ((m - LA.kweight(x)) / 20)
    n, s = q(nhac(), -27.), tieng(); s = q(s, -24.); ghi = lambda t, x: sf.write(ra / t, x.T.astype(np.float32), SR, subtype='FLOAT')
    ghi('nhac.wav', n); ghi('tieng.wav', s)
    demo = LA.master(n + s * 10 ** (-1 / 20), -17., -1.5); ghi('nen.wav', demo)
    if D.get('loi') and pathlib.Path(thu, D['loi'][0]['tep'] + '.flac').exists():
        v = q(giong(thu), -15.); ghi('giong.wav', v); e = np.sqrt(np.convolve((v ** 2).mean(0), np.ones(4800) / 4800, 'same')); e = np.clip(e / (np.percentile(e, 90) + 1e-9), 0, 1); k = 10 ** (-4.5 * np.convolve(e, np.hanning(9600) / np.hanning(9600).sum(), 'same') / 20)
        ghi('phim.wav', LA.master(v + n * k + s * (k * .5 + .5) * 10 ** (1.5 / 20), -14., -1.2))
    print('dài', round(DAI, 2), 'giây')
