"""109 bản nhạc cho phim dài (NH001–109), tự soạn: mỗi phim một giai điệu 4 ô viết tay bằng bậc âm, máy phát triển thành A–A'–B–A''.
Cách viết giai điệu: mỗi ký tự là nửa phách; 1–7 = bậc âm, a–g = 1–7 quãng dưới, A–G = 1–7 quãng trên, _ = ngân tiếp, - = nghỉ."""
import sys, pathlib
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent), str(pathlib.Path(__file__).resolve().parent.parent)]
from ban import *
import nhac as M; from nhac import Bai, bao, pizz, ghita, tranh, nguyet, piano, kem, sao, kenTrong, ken, day_, dayNgat, ma, nem, ukulele, mar, xy, glo
import hieu_dai as H
# ---- nhạc cụ thêm ----
def _t(e): return np.arange(len(e)) / SR
def kazoo(f, d): e = bao(d * .88, .02, .05); t = _t(e); return cong_huong(rang(f * (1 + .012 * np.sin(PI2 * 6 * t)), 20, .45), [(820, 3, 1), (1700, 5, .7), (3000, 7, .3)]) * e * .20
def doo(f, d): e = bao(d * .82, .015, .08); n = len(e); return giong(np.full(n, float(f)) * (1 - .05 * np.exp(-_t(e) * 30)), [(0, 'm'), (.12, 'u'), (.5, 'o'), (1, 'u')], 1.05, 1., .015, 3, .008) * e * .42
def haha(f, d): e = bao(min(d, .16), .006, .07); n = len(e); return giong(np.full(n, float(f)) * (1 + .12 * np.exp(-_t(e) * 18)), [(0, 'a'), (1, 'a')], 1.1, .95, .06, 4) * e * .5
def bau(f, d): e = bao(d * .95, .006, .5) ; t = _t(e); q = f * (1 - .06 * np.exp(-t * 16)) * (1 + .016 * np.sin(PI2 * 5.6 * t) * np.clip(t * 3 - .4, 0, 1)); return song(q, (1, .32, .12, .05)) * e * np.exp(-t * 1.1) * .55
def accord(f, d): e = bao(d * .92, .03, .07); t = _t(e); return loc(rang(f * np.ones(len(t)), 16, .9) + rang(f * 1.006 * np.ones(len(t)), 16, .9), 180, 4200, 1) * e * .13
def huyt(f, d): e = bao(d * .9, .03, .07); t = _t(e); q = f * (1 + .010 * np.sin(PI2 * 5.8 * t) * np.clip(t * 3, 0, 1)) * (1 - .03 * np.exp(-t * 30)); return (np.sin(pha(q)) + .05 * np.sin(2 * pha(q)) + .10 * loc(R(2).standard_normal(len(t)), f * .8, min(f * 1.4, 16000), 1)) * e * .34
def trom(f, d): e = bao(d * .86, .03, .09); t = _t(e); return loc(rang(f * (1 - .07 * np.exp(-t * 11)) * (1 + .006 * np.sin(PI2 * 5 * t)), 18, .8), 90, 2600, 1) * e * .24
def organ(f, d): e = bao(d * .95, .01, .05); t = _t(e); return sum(a * np.sin(PI2 * f * k * t) for k, a in ((.5, .4), (1, 1), (2, .6), (3, .3), (4, .35), (6, .12), (8, .12)) if f * k < 16000) * e * (1 + .08 * np.sin(PI2 * 6.2 * t)) * .15
def hopnhac(f, d): return moc(f, 1.2, [(1, 1, .8), (2.0, .25, .4), (4.1, .3, .15), (6.8, .1, .06)], 6, .10) * .42
def kalim(f, d): return moc(f, .9, [(1, 1, .55), (2.0, .12, .2), (5.9, .22, .08)], 7, .35) * .6
def bass(f, d): L = min(1.4, d + .3); q = T(L); return (loc(dayBat(f, L, .22, .9), None, 900, 1) * .9 + (np.sin(PI2 * f * q) + .45 * np.sin(PI2 * 2 * f * q) + .18 * np.sin(PI2 * 3 * f * q)) * np.exp(-q * 2.2) * .30) * hinh(len(q), .004, .08)
def cua(f, d): e = bao(d * .85, .008, .06); t = _t(e); return loc(rang(f * np.ones(len(t)), 24, .85) + rang(f * 1.008 * np.ones(len(t)), 24, .85), 120, 3800, 1) * e * .14
def vio(f, d): e = bao(d * .96, .07, .12); t = _t(e); return cong_huong(rang(f * (1 + .011 * np.sin(PI2 * 5.6 * t) * np.clip(t * 3, 0, 1)), 22, .85), [(480, 2, 1), (1100, 3, .8), (2700, 4, .6)]) * e * .15
def harmo(f, d): e = bao(d * .92, .03, .08); t = _t(e); return loc(rang(f * np.ones(len(t)), 14, .7), 350, 5200, 1) * e * (1 + .22 * np.sin(PI2 * 5.4 * t)) * .15
def vg(f, d): e = bao(d * .8, .003, .03); t = _t(e); return loc(np.where((f * t) % 1 < .5, 1., -1.), 60, 9000, 1) * e * .15
def vg4(f, d): e = bao(d * .7, .003, .03); t = _t(e); return loc(np.where((f * t) % 1 < .25, 1., -1.), 60, 9000, 1) * e * .14
def tamg(f, d): e = bao(d * .85, .004, .03); t = _t(e); return (2 * np.abs(2 * ((f * t) % 1) - 1) - 1) * e * .42
def bason(f, d): e = bao(d * .72, .015, .06); t = _t(e); return cong_huong(rang(f * np.ones(len(t)), 22, .6), [(450, 4, 1), (1150, 6, .5)]) * e * .26
def clav(f, d): return (dayBat(f, .9, .95, .7) + .5 * dayBat(f * 2, .9, .95, .5)) * .62
def hoxuong(f, d): e = bao(d, .25, .35); n = len(e); return sum(giong(np.full(n, float(f) * k), [(0, 'o'), (.5, 'a'), (1, 'o')], .95 + .05 * i, 1.1, .02, i, .01) for i, k in enumerate((.997, 1.004))) * e * .20
def sak(f, d): e = bao(d * .93, .07, .10); t = _t(e); q = f * (1 - .07 * np.exp(-t * 14)) * (1 + .018 * np.sin(PI2 * 4.6 * t) * np.clip(t * 2 - .4, 0, 1)); return (np.sin(pha(q)) + .2 * np.sin(2 * pha(q)) + .75 * loc(R(int(f)).standard_normal(len(t)), f, f * 4, 1) * .5) * e * .36
NC = dict(pizz=pizz, ghita=ghita, tranh=tranh, nguyet=nguyet, piano=piano, kem=kem, sao=sao, tuba=kenTrong, ken=ken, day=day_, ngat=dayNgat, ma=ma, nem=nem, uku=ukulele, mar=mar, xy=xy, glo=glo, kazoo=kazoo, doo=doo, haha=haha, bau=bau, accord=accord, huyt=huyt, trom=trom, organ=organ, hop=hopnhac, kal=kalim, bass=bass, cua=cua, vio=vio, harmo=harmo, vg=vg, vg4=vg4, tam=tamg, bason=bason, clav=clav, ho=hoxuong, sak=sak)
TO = dict(pizz=.52, ghita=.46, tranh=.52, nguyet=.56, piano=.56, kem=.36, sao=.32, ken=.50, day=.34, ngat=.42, ma=.24, uku=.5, mar=.46, xy=.36, glo=.40, kazoo=.44, doo=.46, haha=.42, bau=.50, accord=.42, huyt=.25, trom=.54, organ=.40, hop=.50, kal=.52, cua=.38, vio=.44, harmo=.42, vg=.36, vg4=.36, tam=.40, bason=.62, clav=.46, ho=.55, sak=.34, nem=.3, tuba=.5, bass=.5)
TANG = dict(dur=(0, 2, 4, 5, 7, 9, 11), mol=(0, 2, 3, 5, 7, 8, 10), har=(0, 2, 3, 5, 7, 8, 11), dor=(0, 2, 3, 5, 7, 9, 10), mix=(0, 2, 4, 5, 7, 9, 10), lyd=(0, 2, 4, 6, 7, 9, 11), phr=(0, 1, 4, 5, 7, 8, 10), oan=(0, 2, 3, 5, 7, 9, 10), nhat=(0, 1, 5, 5, 7, 8, 12), hun=(0, 2, 3, 6, 7, 8, 11))
TEN = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11)
TRONG = {
 'hai': {'w': 'x...o.x.....x...', 'W': '....x.......o.x.', 'l': '..x...x...x...x.'}, 'diu': {'l': 'x.o.x.o.x.o.x.o.'}, 'ron': {'w': 'x.....o...x.....', 'l': '....o.......o...'}, 'khong': {},
 'hanh': {'k': 'x.......x.......', 's': '..x.x.x...x.xxx.', 'x': 'x.......x.......'}, 'rock': {'k': 'x.....x.x.......', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.'}, 'disco': {'k': 'x...x...x...x...', 's': '....x.......x..o', 'h': '..x...x...x...x.'},
 'samba': {'k': 'x..xx..xx..xx..x', 'w': 'x.x..x.x.x..x.x.', 'l': 'xoxoxoxoxoxoxoxo', 's': '..o..o.x..o..o.x'}, 'dan': {'m': 'x...x.x.x...x...', 'T': 'x.........o.....', 't': '......o.....x.o.'}, 'hoi': {'T': 'x..x..x.x...x...', 't': '......x...x.x.x.', 'x': 'x...x...x...x.x.', 'm': 'x.x.x.x.x.x.x.x.'},
 'vo': {'T': 'x.....x...x.....', 'w': '....x.......x.x.', 'x': 'x...............', 'm': 'x..x..x.x..x..x.'}, 'swing': {'k': 'x.......x.......', 'v': '....x.......x...', 'h': 'x...x..ox...x..o'}, 'latin': {'w': 'x..x..x...x.x...', 'l': 'x.xxx.xxx.xxx.xx', 'k': 'x.....x.x.....x.'}, 'tango': {'k': 'x.....x.x.......', 's': '......x...x...x.', 'w': 'x...x...x...x...'},
 'nang': {'T': 'x.......x.x.....', 's': '....x.......x...', 'k': 'x...x...x...x...'}, 'lofi': {'k': 'x.......o.x.....', 's': '....x.......x...', 'h': 'x.xox.xox.xox.xo'}, 'ska': {'k': 'x...x...x...x...', 'l': '..x...x...x...x.', 's': '....x.......x...'}, 'reggae': {'k': '........x.......', 'W': '........x.......', 'h': '..x...x...x...x.', 'l': 'o...o...o...o...'},
 'chay': {'k': 'x...x...x...x...', 's': '..x...x...x...xo', 'h': 'xoxoxoxoxoxoxoxo'}, 'may': {'w': 'x.x.x.x.x.x.x.x.', 'x': '....x.......x...', 'k': 'x.......x.......', 'W': '...o...o...o..oo'}, 'tich': {'w': 'x...o...x...o...', 'W': '..............x.'}, 'chip': {'k': 'x.....x.x.....x.', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.xx'}, 'sam': {'T': 'x...............', 'x': 'x...............', 't': '........o.....o.'}, 'vo2': {'k': 'x.......x..x....', 'v': '....x..x....x..x', 'm': 'x.x...x.x.x...x.'},
 'van': {'k': 'x...........', 'l': '....x...x...'}, 'van2': {'T': 'x...........', 'w': '....x...x...', 'x': 'x...........'}, 'van3': {'l': 'x...o...o...'}}
def _g(q): return lambda: q
NHAN = dict(ga=lambda: H.gaMai(4), gt=lambda: H.gaTrong(), vit=lambda: H.vit(2), cho=lambda: H.lay('chó2')[:, :int(.7 * SR)], giot=lambda: giot(620, .1), keng=lambda: H.keng(2500, .6, 1), coi=lambda: H.coi(.18, 470), servo=lambda: H.servo(.35, 200, 520), vut=lambda: vut(.45, 500, 4200, 2., .8), dong=lambda: dong(196, 3., 2.6), sam=lambda: H.sam2(1.8), loxo=lambda: loxo(.5, 260, 12), bup=lambda: H.bup(150), tick=lambda: H.cach_(1, 1500), hup=lambda: H.hup(.6, 3), xeo=lambda: H.lay('xèo')[:, :int(1.2 * SR)], ngap=lambda: H.lay('ngáp'), ngay=lambda: H.lay('ngáy')[0][:int(1.6 * SR)] if H.lay('ngáy').shape[0] else 0, ech=lambda: H.N.ech(3), xu=lambda: H.lay('xu')[:, :int(.8 * SR)], tuyt=lambda: H.tuyt(.3), soi=lambda: H.soiKhoc(1.), chuong=lambda: chuong(1047, 1.4), lap=lambda: tron_l(), nac=lambda: H.nac(1.4), cua=lambda: H.lay('cửa3')[:, :int(1.4 * SR)], trong=lambda: trongDa(80, .7, .6), kinh=lambda: H.lay('nứt')[:, :int(.8 * SR)], sung=lambda: H.gam(.7, (80, 130, 85), .7), muoi=lambda: H.muoi(.8, 700), bit=lambda: H.tron(.5, *[(H.vuong(f, .07), i * .07, 1.) for i, f in enumerate((988, 1319, 1976))]), nuoc=lambda: H.voNuoc(3), buc=lambda: H.gay_(2, .12), dap=lambda: H.noMay(.7, .5), tieng=lambda: H.goPhim(4), rit=lambda: vut(.3, 3800, 1200, 3., .4), cuoi=lambda: H.lay('cười')[:, :int(1.2 * SR)], gio=lambda: H.gioD(1.4, (300, 800, 400))[0])
def tron_l(): return H.tron(.9, *[(gloc(f, .8), i * .05, .4, (i % 3 - 1) * .4) for i, f in enumerate((2093, 2637, 3136, 3520))])
class Khuc:
    """một bản: khóa, thang âm, hòa âm theo bậc, giai điệu; o = số nửa phách mỗi ô (8 hoặc 6)"""
    def __init__(s, bpm, sw, khoa, tang, nhip=4, o=16, vong=True, duoi=0.): s.n = nhip * 2; s.ph = nhip; s.b = Bai(bpm, o * nhip / 4, sw, vong, duoi); s.k = 60 + TEN[khoa] - (12 if TEN[khoa] > 7 else 0); s.t = TANG[tang]; s.o = o
    def hz(s, b, q=0): return 440 * 2 ** ((s.k + s.t[b % 7] + 12 * (b // 7 + q) - 69) / 12)   # b: bậc tính từ 0
    def doc(s, m):
        L = []; m = m.replace(' ', '')
        for i, c in enumerate(m):
            if c == '_' and L and L[-1] is not None and L[-1][0] + L[-1][2] == i: L[-1][2] += 1
            elif c not in '-_': b = int(c) - 1 if c.isdigit() else ('abcdefg'.index(c) - 7 if c in 'abcdefg' else 'ABCDEFG'.index(c) + 7); L.append([i, b, 1])
        return L
    def bam(s, L, P):  # phách mạnh bám nốt hợp âm
        o = []
        for i, b, d in L:
            c = P[(i // s.n) % len(P)] - 1
            if i % s.n in (0, 4) and (b - c) % 7 not in (0, 2, 4): b = min((b + e for e in (-1, 1, -2, 2) if (b + e - c) % 7 in (0, 2, 4)), key=lambda x: abs(x - b))
            o.append((i, b, d))
        return o
    def choi(s, nc, L, tu, q=1, g=1., pan=0., dich=0):
        for i, b, d in L: s.b.not_(NC[nc], s.hz(b + dich, q), tu + i / 2, d / 2 * .96, TO[nc] * g, pan)
    def dem(s, kieu, nc, tr, P, tu, g=.2):
        for j, c in enumerate(P):
            t = tu + j * s.ph; r = c - 1; A = [s.hz(r), s.hz(r + 2), s.hz(r + 4)]; lo = lambda b: (lambda f: f if f < 118 else f / 2 if f < 236 else f / 4)(s.hz(b, -1)); B = lo(r); Q = lo(r + 4); f = NC[nc] if nc else None; h = NC[tr] if tr else None; N = lambda F, tt, d, k=1., p=.2: [s.b.not_(f, x, t + tt, d, g * k * TO[nc] * 1.5, p - .12 * i) for i, x in enumerate(F)]; T_ = lambda x, tt, d, k=1.: h and s.b.not_(h, x, t + tt, d, g * k * .98, -.08)
            if s.ph == 3:
                T_(B if j % 2 == 0 else Q, 0, 1.); [N(A, k, .6, .55) for k in (1, 2)] if f else 0; continue
            if kieu == 'ump': T_(B, 0, .8); T_(Q, 2, .8); [N(A, k, .5, .6) for k in (1, 3)]
            elif kieu == 'rai': T_(B, 0, 3.); [s.b.not_(f, [A[0], A[2], A[0] * 2, A[1] * 2, A[2], A[0] * 2, A[1] * 2, A[2]][k], t + k / 2, .5, g * TO[nc] * (1.7 if k == 0 else 1.25), (k % 4 - 1.5) * .18) for k in range(8)]
            elif kieu == 'quat': [N(A, k, .5, .5 if k % 1 else .62) for k in (0, 1, 1.5, 2.5, 3)]; T_(B, 0, 1.2); T_(Q, 2, 1.2)
            elif kieu == 'nen': N(A, 0, 3.8, .8); T_(B, 0, 3.4)
            elif kieu == 'chay': [s.b.not_(f, x, t + k / 2, .4, g * TO[nc] * (2. if k % 4 == 0 else 1.5), -.2) for k, x in enumerate((A[0], A[0], A[2], A[0], A[1], A[0], A[2], A[1]))]; T_(B, 0, .9); T_(B, 2, .9, .8)
            elif kieu == 'lech': [N(A, k + .5, .25, .6) for k in range(4)]; T_(B, 0, .7); T_(Q, 1.5, .4, .8); T_(B, 2, .7); T_(lo(r + 1), 3.5, .4, .7)
            elif kieu == 'di': N(A, 1, .3, .6); N(A, 2.5, .3, .6); [T_(x, k, .8, .9) for k, x in enumerate((B, lo(r + 2), Q, lo(r + 5)))]
            elif kieu == 'bossa': [N(A, k, .4, .55) for k in (0, 1, 1.5, 2.5, 3.5)]; T_(B, 0, 1.3); T_(Q, 1.5, .4, .8); T_(Q, 2, 1.3); T_(B, 3.5, .4, .8)
            elif kieu == 'tan': [N(A, k, .4, .7) for k in (0, 1, 2, 3)]; [T_(x, k, .4) for x, k in ((B, 0), (B, 1.5), (Q, 2), (B, 3))]
            elif kieu == 'don': [N([A[0] / 2, A[2] / 2, A[0]], k, .3, .9 if k in (0, 1.5, 3) else .5, 0) for k in (0, .5, 1.5, 2, 3, 3.5)]; T_(B, 0, 1.); T_(B, 1.5, .4); T_(B, 3, .6)
            elif kieu == 'tran': T_(B, 0, 3.8); N(A, 2, 1.6, .5)
    def go(s, ten, tu, o, g=.3):
        P = TRONG[ten]
        if P: s.b.go(P, tu, o if s.ph == 4 else int(o * .75), g)
    def nhan(s, ten, L, g=.22, pan=.4):
        x = np.atleast_2d(NHAN[ten]()); x = x / (np.max(np.abs(x)) + 1e-9)
        for i, t in enumerate(L): dat(s.b.x, x, s.b.g(t), g, pan * (-1) ** i, s.b.vong)
def bien(L, n, kieu):
    """phát triển giai điệu: nang = dời lên, dao = lật quanh nốt đầu, gian = rải thưa, chat = thêm nốt lướt"""
    if kieu == 'nang': return [(i, b + (1 if i < 2 * n else 2), d) for i, b, d in L]
    if kieu == 'dao': g = L[0][1]; return [(i, max(-5, 2 * g - b + 4), d) for i, b, d in L]
    if kieu == 'gian': return [(i, b, 2 if i % 4 == 2 else 4) for i, b, d in L if i % 4 == 0 or (i % 4 == 2 and i % n > n - 3)]
    o = []
    for i, b, d in L: o += [(i, b, 1), (i + 1, b + 1, d - 1)] if d >= 2 and i % 4 == 2 else [(i, b, d)]
    return o
# phim: nhịp, lắc, khóa, thang, phách/ô, hòa âm A, hòa âm B, giai điệu 4 ô, dẫn 1, dẫn 2, đệm(kiểu,nhạc cụ,trầm), trống, nhấn, kiểu phát triển đoạn B
Q = {
51: (104, .22, 'D', 'har', 4, '1 1 4 5', '6 4 2 5', '1_-_3-2- 1_-_g_1_ 4-_-6-5- 5__4_2g_', 'bason', 'pizz', 'ump pizz tuba', 'ron', 'nac', 'nang'),
12: (126, .18, 'F', 'dur', 4, '1 6 2 5', '4 3 2 5', '5-3-5-6- A_6_3___ 4-6-A-6- 7_6_5___', 'xy', 'kem', 'quat uku tuba', 'hai', 'hup', 'chat'),
61: (132, 0, 'C', 'dur', 4, '1 5 6 4', '2 5 1 1', '1353 1353 7252 7252 6A3A 6A3A 4_6_A_6_', 'mar', 'xy', 'chay pizz bass', 'disco', 'giot', 'nang'),
93: (76, .2, 'G', 'dur', 4, '1 6 4 5', '4 1 2 5', '5_6_5_3_ A___6_5_ 6_5_3_1_ 2___5___', 'nguyet', 'hop', 'rai ghita bass', 'diu', 'bup', 'gian'),
72: (138, 0, 'A', 'dor', 4, '1 4 1 7', '3 4 6 5', '1-3-45-- 6-4-1-4- 5-3-15-7 7__5_2__', 'kal', 'glo', 'lech organ bass', 'lofi', 'vut', 'dao'),
87: (150, 0, 'E', 'mol', 4, '1 6 3 7', '4 5 6 7', '1_351_53 6_A6_3_A 5_735_7_ 7654_2__', 'vg', 'vg4', 'chay tam tam', 'chip', 'bit', 'nang'),
21: (92, .24, 'Bb', 'mix', 4, '1 1 7 4', '5 4 5 5', '1_1_3_5_ 6_5___-- 7_7_6_4_ 4___-___', 'trom', 'ken', 'di piano tuba', 'swing', 'ngap', 'gian'),
1: (112, 0, 'C', 'dur', 3, '1 1 5 5', '4 1 5 1', '1__3__ 5_____ 7__6__ 5_____', 'trom', 'kem', 'ump accord tuba', 'van2', 'ngap', 'nang'),
41: (118, .12, 'D', 'lyd', 4, '1 2 1 5', '6 2 4 5', '5_3-45_- 6_4-2_6_ A_5-3_1_ 2-4-5___', 'hop', 'kem', 'rai glo pizz', 'ron', 'lap', 'chat'),
31: (66, 0, 'G', 'dur', 4, '1 6 2 5', '4 6 2 1', '5___6_5_ 3___2_1_ 2_3_5___ 6_5_2___', 'sao', 'tranh', 'rai tranh -', 'khong', 'dong', 'gian'),
91: (108, 0, 'D', 'oan', 4, '1 7 4 1', '4 4 7 5', '1_1_3_4_ 5_4_2___ 4_4_6_A_ 5_4_1___', 'ken', 'sao', 'don day tuba', 'nang', 'trong', 'nang'),
69: (116, 0, 'F', 'mix', 4, '1 4 7 1', '2 5 2 5', '1_3_5--3 4_6_A--- 7_4_2--4 3_2_1---', 'cua', 'trom', 'di cua bass', 'may', 'servo', 'dao'),
32: (100, 0, 'E', 'dur', 4, '1 3 4 5', '6 3 4 5', '3_5_7_A_ B___7___ A_6_4_6_ 5_____4_', 'sao', 'huyt', 'rai ghita bass', 'diu', 'gio', 'gian'),
24: (120, .10, 'E', 'har', 4, '1 1 6 5', '4 1 2 5', '1---1-34 5--4-3-- 6---6-5- 5-_-4-7-', 'bass', 'kem', 'lech pizz -', 'ron', 'cua', 'chat'),
46: (134, .08, 'G', 'dur', 4, '1 4 1 5', '4 1 2 5', '1-3-5653 6-6-A_6_ 5-3-1321 2-3-2___', 'nguyet', 'bason', 'ump ghita bass', 'ska', 'ga', 'chat'),
75: (124, 0, 'B', 'mol', 4, '1 6 7 5', '4 6 7 1', '5_-5-7A_ 3_-3-5A_ 4_-4-6B_ 2_4_7___', 'cua', 'glo', 'chay cua bass', 'disco', 'servo', 'nang'),
54: (128, 0, 'A', 'har', 4, '1 4 5 1', '6 3 4 5', '1_3-5-3- 4-6-A_6_ 7-5-4-2- 3-2-1___', 'ken', 'mar', 'bossa ghita bass', 'latin', 'xeo', 'chat'),
81: (142, 0, 'D', 'hun', 4, '1 1 4 5', '2 1 2 5', '1-5-1-5- 3_4_5___ 4-6-4-6- 7_6_5___', 'ma', 'accord', 'ump accord tuba', 'hanh', 'loxo', 'dao'),
11: (136, 0, 'Bb', 'dur', 4, '1 4 2 5', '6 4 2 5', '5__51_3_ 4__6A___ 6__52_4_ 5_5_7___', 'ken', 'trom', 'don ken tuba', 'hanh', 'ga', 'nang'),
2: (108, .26, 'A', 'mol', 4, '1 4 5 1', '6 2 5 5', '1-3-5-3- 6-4---4- 5-7-2-4- 3-1-----', 'pizz', 'bason', 'di pizz bass', 'tich', 'buc', 'dao'),
13: (146, 0, 'E', 'mix', 4, '1 1 4 7', '5 4 1 5', '1-1354-- 1-1357-- 6-46A--- 7_6_4_2_', 'cua', 'vg', 'don cua bass', 'rock', 'dap', 'nang'),
50: (114, .06, 'D', 'phr', 4, '1 2 1 7', '4 1 2 1', '5_4332_- 2_345_4_ 3_2112_- 7___2___', 'kem', 'nguyet', 'chay nguyet bass', 'latin', 'coi', 'chat'),
79: (122, 0, 'G', 'dor', 4, '1 7 1 4', '4 1 7 5', '1_345_7_ 7_542_4_ 5_321_3_ 4_6_A___', 'nguyet', 'cua', 'lech organ bass', 'vo2', 'coi', 'nang'),
66: (156, 0, 'A', 'hun', 4, '1 4 5 1', '6 4 5 5', '1_7_1-3- 4_3_4-6- 5_4_5-7- A_5_3_1_', 'accord', 'kem', 'ump accord tuba', 'hanh', 'dap', 'dao'),
55: (74, .28, 'C', 'mol', 4, '1 6 4 5', '2 5 1 5', '1___3___ A_____5_ 6___4___ 5__4_2__', 'trom', 'bason', 'di piano bass', 'swing', 'sung', 'gian'),
4: (120, 0, 'A', 'dur', 4, '1 5 4 1', '2 3 4 5', '3-5-A-5- 7-5-2-5- 6-A-6-4- 5-3-1---', 'kal', 'hop', 'rai kal pizz', 'diu', 'giot', 'chat'),
82: (96, 0, 'F', 'lyd', 3, '1 2 1 2', '3 6 2 5', '5____3 6____4 5__3_1 2____-', 'ma', 'glo', 'nen nem bass', 'van3', 'hup', 'nang'),
92: (84, 0, 'C', 'mol', 4, '1 7 6 5', '4 1 2 5', '1_____2_ 2_____7_ 6_1_3_6_ 5_______', 'day', 'ken', 'don ngat tuba', 'nang', 'kinh', 'gian'),
35: (130, 0, 'D', 'oan', 4, '1 4 7 1', '5 4 7 5', '1-1_3-4- 6_4-_4-- 7-7_5-4- 5_4-1---', 'nguyet', 'sao', 'chay ngat bass', 'vo', 'vut', 'chat'),
26: (112, 0, 'Eb', 'dur', 4, '1 5 6 4', '4 2 5 1', '1_1_5_5_ 7___5___ 6_6_A_A_ 4___-___', 'ken', 'harmo', 'don ngat tuba', 'hanh', 'ngay', 'nang'),
7: (128, .14, 'G', 'dur', 4, '5 4 2 1', '3 6 2 5', '5_4_2_7- A_6_4_1- 6_5_4_2- 5_3_1___', 'huyt', 'pizz', 'quat uku bass', 'hai', 'tick', 'dao'),
84: (110, 0, 'E', 'dor', 4, '1 4 1 5', '3 7 4 5', '1-5-1-6- 4-A-4-B- 3-7-3-A- 2_5_7___', 'kal', 'cua', 'lech nem bass', 'may', 'keng', 'chat'),
37: (144, 0, 'D', 'har', 4, '1 5 1 5', '4 1 2 5', '1234 5135 7654 2572 3215 1353 2_7_5___', 'clav', 'vio', 'ump clav bass', 'tich', 'keng', 'dao'),
43: (116, 0, 'F', 'dur', 4, '1 1 5 5', '4 1 5 1', '1-1-3-1- 5-3-1--- 2-2-4-2- 7-5-2---', 'kazoo', 'bason', 'ump pizz tuba', 'hanh', 'vit', 'nang'),
27: (140, 0, 'C', 'dur', 4, '1 6 2 5', '3 6 2 5', '5_6545-- A_7676-- 6_5434-- 2_3_4_7_', 'xy', 'ken', 'ump accord tuba', 'hanh', 'lap', 'chat'),
56: (98, 0, 'G', 'har', 4, '1 4 5 1', '6 4 5 5', '1___5_4_ 6___4___ 7___6_5_ 3_____--', 'trom', 'accord', 'tan ngat tuba', 'tango', 'sung', 'nang'),
97: (124, .10, 'D', 'dur', 4, '1 4 5 1', '6 3 4 5', '1_2_3_5_ 6_5_4___ 7_6_5_4_ 5_3_1___', 'piano', 'huyt', 'rai piano bass', 'hai', 'cho', 'chat'),
62: (82, .16, 'F', 'dur', 4, '1 6 4 5', '2 3 4 5', '3_5___3_ A_____5_ 6_4___1_ 2_______', 'vg4', 'piano', 'lech piano bass', 'lofi', 'servo', 'gian'),
14: (148, 0, 'C', 'mol', 4, '1 1 6 7', '4 4 5 5', '1-1-2-3- 3-3-4-5- 6-6-7-A- B_____--', 'kem', 'ken', 'chay ngat bass', 'chay', 'sung', 'nang'),
71: (118, .12, 'C', 'dur', 4, '1 1 1 5', '1 1 1 5', '5-5-6-5- 5-5-6-5- 5-5-6-5- 7_5_2_--', 'glo', 'pizz', 'ump pizz bass', 'tich', 'chuong', 'chat'),
17: (90, 0, 'E', 'mol', 4, '1 7 6 7', '3 7 4 5', '1__1_3_5 4__2_7__ 6__6_A_6 7_____2_', 'ho', 'ken', 'don day tuba', 'nang', 'sam', 'nang'),
45: (106, .08, 'A', 'dur', 4, '1 4 6 2', '4 5 3 6', '5_3_5_A_ 6_4_6___ 3_1_3_6_ 4_2_4___', 'uku', 'vio', 'quat ghita bass', 'diu', 'giot', 'dao'),
59: (120, 0, 'G', 'dor', 3, '1 7 1 4', '3 7 4 1', '1_3_5_ 4_2_7_ 5_3_1_ 4____-', 'accord', 'huyt', 'ump accord bass', 'van', 'nuoc', 'nang'),
38: (132, 0, 'A', 'oan', 4, '1 4 1 7', '4 5 7 1', '5_5-3-4- 4_6-A--- 5_4-3-1- 2_4-7---', 'tranh', 'xy', 'chay nguyet bass', 'vo', 'xeo', 'chat'),
86: (110, .30, 'Bb', 'dur', 4, '1 6 2 5', '4 2 3 5', '3-5-A--5 6--5-3-- 4-6-B--6 7--6-5--', 'doo', 'kem', 'di pizz bass', 'swing', 'vut', 'chat'),
3: (178, 0, 'E', 'mol', 4, '1 6 7 5', '4 6 7 5', '1353 5353 3A6A 6A6A 2747 7474 5_7_2___', 'xy', 'ngat', 'chay ngat bass', 'chay', 'rit', 'nang'),
29: (130, 0, 'G', 'dur', 4, '1 2 5 1', '4 3 2 5', '5-3-5_35 6-4-6_46 7-5-4_24 3-5-1___', 'huyt', 'ken', 'bossa ghita bass', 'samba', 'tuyt', 'chat'),
63: (122, 0, 'C', 'har', 4, '1 1 4 5', '6 4 2 5', '1-_-5-5- 4-3-1--- 6-_-4-4- 5-4-7---', 'mar', 'bason', 'tan pizz bass', 'tango', 'loxo', 'dao'),
74: (112, 0, 'F', 'dur', 4, '1 6 5 1', '4 2 5 5', '1_2_3_5_ 6_5_3___ 5_3_2_g_ 1_2_1___', 'sao', 'nguyet', 'ump nguyet bass', 'hoi', 'dong', 'nang'),
95: (100, .10, 'Eb', 'dur', 4, '1 4 2 5', '6 3 4 5', '5_A_5_3_ 4_6_A___ 6_4_2_4_ 5_7_-xx-'.replace('x', '2'), 'hop', 'sao', 'rai glo pizz', 'diu', 'xu', 'chat'),
20: (126, 0, 'D', 'dur', 4, '1 5 6 4', '2 5 3 6', '1_3_---- 7_5_---- 6_A_---- 4_6_----', 'piano', 'pizz', 'ump pizz bass', 'ron', 'tick', 'dao'),
67: (102, 0, 'G', 'har', 4, '1 5 1 5', '4 1 2 5', '1-2-3-1- 5-4-2--- 3-4-5-3- 7-5-2---', 'bason', 'trom', 'di clav bass', 'tich', 'buc', 'dao'),
96: (138, 0, 'C', 'dur', 4, '1 2 6 5', '4 6 2 5', '5653 5_3_ 6_5_2___ 3_5_6_A_ 6_5_2___', 'nguyet', 'ken', 'quat tranh bass', 'hoi', 'hup', 'chat'),
47: (116, .14, 'A', 'dur', 4, '1 5 2 5', '6 4 2 5', 'A-5-A-5- 7-5-4--- 6-4-6-4- 5-4-2---', 'hop', 'kal', 'ump pizz -', 'tich', 'giot', 'nang'),
6: (104, .08, 'C', 'mix', 4, '1 7 4 1', '5 7 4 5', '1___1_3_ 4___2___ 6___4_3_ 5_3_1___', 'trom', 'pizz', 'don pizz tuba', 'nang', 'nac', 'nang'),
22: (118, 0, 'D', 'dor', 4, '1 4 1 7', '4 1 3 7', '1--3--4- 6--4--1- 5--3--1- 7--2-----'[:-1], 'sak', 'pizz', 'chay pizz bass', 'vo2', 'vut', 'chat'),
85: (78, .10, 'G', 'mix', 4, '1 4 1 7', '4 1 7 5', '5___3_1_ 6_4_____ 5_3_1___ 7___2___', 'organ', 'huyt', 'lech organ bass', 'reggae', 'ngap', 'gian'),
33: (152, .06, 'F', 'dur', 4, '1 4 5 1', '2 5 3 6', '5555 --3- 6666 --4- 7777 --5- A-5-3-1-', 'haha', 'xy', 'ump uku tuba', 'hai', 'cuoi', 'nang'),
52: (108, 0, 'C', 'har', 3, '1 4 5 1', '6 2 5 1', '5__345 6____4 7__654 5____-', 'organ', 'vio', 'ump organ tuba', 'van', 'hup', 'dao'),
77: (88, .10, 'G', 'dur', 4, '1 6 4 5', '4 3 2 5', '5_6_A___ 6_5_3___ 4_6_5_4_ 3_2_2___', 'harmo', 'ghita', 'rai ghita bass', 'diu', 'tick', 'gian'),
48: (94, 0, 'D', 'mol', 4, '1 7 6 5', '6 7 1 5', '1___5___ 4_3_2___ 6___A___ 7_6_5_--', 'ken', 'kazoo', 'don day tuba', 'nang', 'loxo', 'nang'),
8: (108, .12, 'E', 'dor', 4, '1 1 4 4', '3 4 1 5', '1--1-3-4 5--3-1-- 4--4-6-7 A--6-4--', 'cua', 'mar', 'lech clav bass', 'rock', 'xeo', 'chat'),
70: (136, 0, 'C', 'dur', 4, '1 4 2 5', '6 4 5 5', '5-5-A_5- 6-6-4___ 6-6-B_6- 7-6-5_--', 'ken', 'xy', 'chay ngat bass', 'chay', 'gt', 'nang'),
88: (140, 0, 'A', 'mol', 4, '1 7 6 7', '4 5 6 7', '5_5_A_B_ B_7___4_ A_6_3_6_ 7___B___', 'vg', 'ken', 'chay tam bass', 'chip', 'bit', 'nang'),
80: (86, 0, 'B', 'dor', 4, '1 4 6 3', '2 5 1 4', '1_5_7___ 6_A_4___ 3_6_A___ 5___7___', 'glo', 'ho', 'nen nem bass', 'khong', 'gio', 'dao'),
15: (128, 0, 'D', 'mix', 4, '1 4 5 1', '7 4 5 5', '1-1-5--5 6-6-4--4 5-5-2--2 3-2-1---', 'trom', 'glo', 'don ngat tuba', 'hanh', 'keng', 'chat'),
99: (144, 0, 'C', 'mol', 4, '1 6 4 5', '7 3 4 5', '1_--3-5- 6_--A-6- 4_--6-4- 5_4_2_7_', 'ken', 'ngat', 'don ngat tuba', 'nang', 'bup', 'nang'),
25: (116, 0, 'F', 'dur', 3, '1 6 2 5', '4 1 5 1', '5_6_5_ 3____1 4_6_4_ 2____-', 'accord', 'vio', 'ump accord bass', 'van', 'keng', 'chat'),
34: (100, 0, 'A', 'mix', 4, '1 7 1 4', '5 4 7 1', '1_1_--5- 4_2_--4- 5_3_--5- 6_4_--1-', 'ho', 'kem', 'don tuba tuba', 'nang', 'keng', 'chat'),
53: (114, .20, 'E', 'har', 4, '1 4 1 5', '6 2 5 5', '1-3-5_3- 4-6-A_6- 5-3-1_3- 2-4-7___', 'kem', 'glo', 'ump pizz bass', 'ron', 'soi', 'dao'),
42: (120, .10, 'G', 'dur', 4, '5 4 3 2', '1 7 6 5', 'B-A-7-5- A-6-4-1- 7-5-3-g- 6-4-2---', 'mar', 'trom', 'ump kal bass', 'hai', 'rit', 'dao'),
57: (118, .06, 'D', 'dur', 4, '1 2 5 1', '3 6 2 5', '5--6-5-3 4--6-4-2 7--5-4-2 3--5-1--', 'huyt', 'mar', 'bossa ghita bass', 'latin', 'nuoc', 'chat'),
64: (112, 0, 'Bb', 'mol', 4, '1 6 7 5', '4 1 2 5', '1_5_3_5_ 6_3_A_3_ 7_4_2_4_ 5___7___', 'vg4', 'nem', 'chay nem bass', 'lofi', 'cua', 'chat'),
90: (148, 0, 'C', 'dur', 4, '1 5 2 4', '6 5 4 5', '1_5-1_5- 2_5-7_5- 6_4-6_4- A_6-4_--', 'trom', 'xy', 'lech organ bass', 'ska', 'loxo', 'nang'),
94: (72, 0, 'E', 'oan', 4, '1 4 7 1', '3 4 5 1', '5_4_3_4_ 6___4___ 7_5_4_2_ 1_______', 'tranh', 'bau', 'rai tranh -', 'khong', 'dong', 'gian'),
16: (128, .10, 'G', 'mix', 4, '1 7 4 1', '2 4 5 5', '5_5-7-5- 4_2-4--- 6_6-A-6- 5_3-1---', 'ken', 'cua', 'lech clav bass', 'rock', 'tick', 'nang'),
73: (120, 0, 'F', 'lyd', 4, '1 2 2 1', '6 5 5 6', '1_3_5_A_ B_6_4_2_ 2_4_6_B_ A_5_3_1_', 'cua', 'hop', 'chay nem bass', 'disco', 'rit', 'dao'),
39: (126, 0, 'G', 'dur', 4, '1 5 6 5', '4 6 2 5', '5_A_5653 2_5_2___ 3_6_3532 5_2_g___', 'ken', 'sao', 'quat nguyet tuba', 'hoi', 'dong', 'chat'),
9: (102, .22, 'F', 'dor', 4, '1 4 7 1', '3 2 7 5', '1-_-5-_- 6-4----- 7-_-4-_- 5-3-----', 'pizz', 'kem', 'di pizz bass', 'ron', 'cho', 'dao'),
23: (70, 0, 'D', 'nhat', 4, '1 1 5 1', '6 5 1 5', '1___2_1_ 5___6_5_ A_7_5___ 5_2_1___', 'sak', 'tranh', 'rai tranh -', 'khong', 'dong', 'gian'),
40: (106, .32, 'A', 'dur', 4, '1 6 2 5', '4 3 2 5', '5-_3--1_ -3_6--5_ 4-_6--2_ -4_5--7_', 'trom', 'nguyet', 'di piano bass', 'swing', 'bup', 'dao'),
60: (122, .20, 'C', 'dur', 4, '1 6 2 5', '3 6 4 5', '3-45-3-5 A-76-3-6 4-56-4-6 7-65-2--', 'piano', 'bason', 'ump piano tuba', 'hai', 'ech', 'nang'),
83: (126, 0, 'D', 'dur', 3, '1 5 6 4', '2 5 1 1', '3__4_5 7____5 A__6_3 4____-', 'day', 'glo', 'ump day bass', 'van', 'lap', 'chat'),
18: (104, 0, 'C', 'har', 4, '1 4 2 5', '6 4 7 5', '5__4321_ 4__6A___ 2__4654_ 5__7_---', 'bason', 'organ', 'tan piano tuba', 'tango', 'sam', 'nang'),
98: (124, .14, 'A', 'dur', 4, '1 2 5 1', '4 1 2 5', '3-3-5-3- 4-6-4--- 2-2-5-7- 5-3-1---', 'uku', 'xy', 'quat uku bass', 'hai', 'chuong', 'chat'),
49: (130, 0, 'E', 'har', 4, '1 4 5 6', '4 7 3 5', '1_5_4321 6_A_6___ 7_5_4_2_ 3_6_A___', 'clav', 'kem', 'chay clav bass', 'hai', 'ech', 'dao'),
76: (68, 0, 'C', 'dur', 4, '1 5 6 3', '4 1 2 5', '3___2_1_ 2___g___ 3___5_6_ 5_______', 'piano', 'vio', 'rai piano -', 'khong', 'tick', 'gian'),
65: (120, .10, 'D', 'dor', 4, '1 1 4 7', '3 4 5 5', '1-1---3- 5-5---3- 6-6---4- 7-4-2---', 'kal', 'servo_', 'lech pizz bass', 'may', 'buc', 'nang'),
10: (112, 0, 'G', 'dur', 4, '1 5 4 5', '6 3 2 5', '5432 1_3_ 7654 2_5_ 6543 1_4_ 5_4_2___', 'clav', 'cua', 'rai clav bass', 'lofi', 'trong', 'chat'),
28: (84, 0, 'F', 'mol', 4, '1 4 2 5', '6 3 4 5', '1___5___ 6_4_____ 4___2___ 5_7_____', 'piano', 'kem', 'nen day bass', 'tich', 'buc', 'gian'),
58: (108, .08, 'B', 'har', 4, '1 6 4 5', '2 1 6 5', '1_3-5_3- 6_A-3_A- 4_6-A_6- 5_4-7_--', 'glo', 'bason', 'rai hop pizz', 'ron', 'nac', 'dao'),
68: (92, 0, 'D', 'dur', 4, '1 3 4 5', '6 4 2 5', '1_3_5___ 7_5_3___ 6_4_1_4_ 5_____2_', 'vio', 'ghita', 'rai ghita bass', 'diu', 'soi', 'gian'),
100: (134, 0, 'Bb', 'dur', 4, '1 5 1 4', '2 5 4 5', '1_1-3-5- 7_5-2--- A_5-3-1- 4_6-4-xx'.replace('x', '4'), 'ken', 'bason', 'ump clav tuba', 'hanh', 'loxo', 'chat'),
36: (76, 0, 'A', 'oan', 4, '1 4 1 5', '3 4 7 1', '1_3_4_5_ 6_____4_ 5_4_3_1_ 2_______', 'vio', 'bau', 'rai nguyet bass', 'dan', 'gio', 'nang'),
44: (118, .16, 'E', 'har', 4, '1 5 1 4', '6 7 4 5', '3432 1_g_ 2_4_7___ 3432 5_3_ 6_4_1___', 'kem', 'clav', 'ump clav bass', 'ron', 'tick', 'chat'),
19: (142, .04, 'C', 'dur', 4, '1 2 5 4', '3 2 4 5', '1234 5_5_ 2345 6_6_ 7654 2_2_ 6___4___', 'xy', 'trom', 'chay pizz bass', 'chay', 'vut', 'dao'),
78: (64, .12, 'F', 'dur', 4, '1 4 6 5', '4 3 2 5', '5_3_5___ 6_4_____ A_6_3___ 2___5___', 'hop', 'cua', 'nen nem bass', 'diu', 'ngay', 'gian'),
89: (126, 0, 'C', 'mix', 4, '1 7 4 1', '4 1 7 5', '5_3_1_3_ 4_2_7_2_ 6_4_6_A_ 5___-___', 'tam', 'vg4', 'rai vg4 tam', 'chip', 'bit', 'chat'),
30: (108, .18, 'E', 'dur', 4, '1 4 1 5', '6 2 3 5', '1_3-5-6- 6_4-1--- 5_3-1-3- 2_4-5---', 'huyt', 'harmo', 'di ghita bass', 'hai', 'cho', 'nang'),
5: (160, 0, 'G', 'har', 4, '1 1 5 5', '4 4 1 5', '5#55 3535'.replace('#', '6') + ' 1353 1353 2454 7454 5_4_2_7_', 'vio', 'ma', 'chay ngat bass', 'ron', 'muoi', 'dao'),
}
CHUNG = {  # nhạc dùng chung, cùng cách viết
'NH004': (128, 0, 'E', 'mix', 4, '1 7 4 1', '6 7 1 5', '1_1_3_4_ 5_4_2_4_ 6_6_A_6_ 5_3_1_--', 'ken', 'cua', 'don cua bass', 'rock', 'trong', 'nang'),
'NH005': (134, .04, 'G', 'oan', 4, '1 4 7 1', '4 5 4 1', '5-5-7_5- 4-3-1--- 7-7-A_7- 5-4-1---', 'nguyet', 'xy', 'chay ngat tuba', 'vo', 'keng', 'chat'),
'NH006': (104, .06, 'A', 'lyd', 4, '1 2 6 2', '3 6 2 5', '3_5_A_B_ 6___4_2_ 3_6_A___ 4_2_6___', 'glo', 'sao', 'rai hop bass', 'diu', 'lap', 'gian'),
'NH007': (96, 0, 'D', 'dur', 4, '1 5 6 4', '2 6 4 5', '5_6_A___ 7_5_2___ A_6_3_5_ 6_____--', 'sao', 'ken', 'don day tuba', 'nang', 'dong', 'nang'),
'NH019': (80, 0, 'E', 'lyd', 4, '1 2 6 3', '4 2 1 5', '1___5___ 6_____B_ A___6___ 7_______', 'ma', 'day', 'nen nem bass', 'khong', 'lap', 'gian'),
# bổ sung khi làm lô 2
'NH110': (72, 0, 'F', 'dur', 4, '1 5 6 4', '4 5 3 6', '5___6_5_ 3_____2_ 1_2_3_5_ 6_______', 'piano', 'vio', 'rai kal bass', 'khong', 'lap', 'gian'),
'NH111': (66, 0, 'D', 'oan', 4, '1 4 5 1', '4 1 7 5', '5___4_2_ 1_____2_ 4_5_7_5_ 4_______', 'bau', 'piano', 'nen day bass', 'khong', 'lap', 'gian'),
'NH112': (120, 0, 'A', 'mol', 4, '1 1 6 5', '4 4 5 5', '1-1-1-2- 3-3-3-2- 6-6-5-4- 5-5-5-5-', 'pizz', 'ngat', 'chay ngat bass', 'tich', 'keng', 'nang'),
'NH113': (160, 0, 'E', 'mol', 4, '1 7 6 5', '4 1 2 5', '1231 5-5- 7127 4-4- 6716 3-3- 5432 5-5-', 'xy', 'ken', 'chay pizz tuba', 'chay', 'vut', 'nang'),
'NH114': (96, .18, 'C', 'mol', 4, '1 4 1 5', '6 4 2 5', '1---3-2- 1---5--- 4---3-2- 7-5-----', 'pizz', 'bason', 'ump pizz tuba', 'ron', 'nac', 'dao'),
'NH115': (104, 0, 'G', 'dur', 4, '1 6 4 5', '6 4 1 5', '5-5_6_A_ B_A_6___ 5_6_A_C_ B_______', 'ken', 'sao', 'don day tuba', 'nang', 'dong', 'nang'),
'NH116': (84, .24, 'Bb', 'dur', 4, '1 6 2 5', '4 3 2 5', '3__5__6_ 5_3_2___ 4__6__A_ 7_6_5___', 'uku', 'huyt', 'rai uku bass', 'lofi', 'giot', 'gian'),
'NH117': (116, .2, 'D', 'mix', 4, '1 7 4 1', '4 1 5 5', '1-3-5-5- 6-5---3- 4-4-3-2- 1---5---', 'kazoo', 'tuba', 'ump uku tuba', 'hai', 'nac', 'chat')}
NC['servo_'] = lambda f, d: H.servo(max(.12, min(d, .3)), f, f * 1.5, int(f)) * 1.1; TO['servo_'] = .5
def soan(r, dai=16):
    bpm, sw, kh, tg, ph, PA, PB, m, l1, l2, de, tro, nh, kb = r; k = Khuc(bpm, sw, kh, tg, ph, dai); n = k.n; PA, PB = ([int(x) for x in p.split()] for p in (PA, PB)); kieu, nd, tr = de.split(); tr = None if tr == '-' else tr; L = k.doc(m); A = k.bam(L, PA); B = k.bam(bien(A, n, kb), PB); K = 4 * ph
    A2 = [x if x[0] < 3 * n else (3 * n + (x[0] - 3 * n), x[1], x[2]) for x in A]; cuoi = [x for x in A if x[0] < 3 * n] + [(3 * n, 4, 2), (3 * n + 2, 6 if PA[3] in (5, 7) else 2, 2), (3 * n + 4, 0 if PA[3] not in (5, 7) else 1, n - 5)]; cuoi = k.bam(cuoi, PA)
    q1 = 0 if l1 in ('trom', 'bason', 'bass', 'ho', 'tuba') else 1; q2 = 0 if l2 in ('trom', 'bason', 'ho', 'kem', 'vio', 'cua', 'accord', 'organ') else 1; hoa = 1 if l2 in ('hop', 'glo', 'xy', 'kal') and q1 == 1 else 0
    k.dem(kieu, nd, tr, PA, 0, .25); k.choi(l1, A, 0, q1, 1., -.12)
    k.dem(kieu, nd, tr, PA, K, .28); k.choi(l1, A2, K, q1, .95, -.12); k.choi(l2, bien(A, n, 'gian'), K, q2, .55, .3, -2 if q2 else 2)
    k.dem(kieu, nd, tr, PB, 2 * K, .28); k.choi(l2, B, 2 * K, q2, 1.05, .15)
    k.dem(kieu, nd, tr, PA, 3 * K, .30); k.choi(l1, cuoi, 3 * K, q1, 1., -.12); k.choi(l2, cuoi, 3 * K, q2 + hoa, .5, .3)
    if tro != 'khong':
        k.go(tro, K, 4, .24); k.go(tro, 2 * K, 4, .24); k.go(tro, 3 * K, 4, .28)
        if tro in ('disco', 'rock', 'samba', 'hoi', 'chay', 'latin', 'chip', 'ska', 'hanh', 'swing', 'reggae', 'vo', 'nang', 'tango', 'van', 'van2'): k.go(tro, 0, 4, .20)
    else: [k.dem('nen', 'nem', None, P, u * K, .34 if u < 3 else .42) for u, P in enumerate((PA, PA, PB, PA))]
    k.nhan(nh, [K - 1, 2 * K - 1, 3 * K - 1.5, 4 * K - 1], .15); v = {'khong': (2.2, .32), 'diu': (1.6, .25), 'nang': (1.5, .22), 'chip': (.5, .08), 'chay': (.7, .13), 'tich': (1.2, .22)}.get(tro, (1.0, .17)); return k.b.xong(*v), True
def mo_dau():
    k = Khuc(132, 0, 'C', 'dur', 4, 7, False, 2.); m = k.bam(k.doc('1-1-3-5- A___5___ 6-6-4-6- 5_3_2___ 1-1-3-5- A___B___ A_______'), [1, 6, 4, 5, 1, 5, 1]); P = [1, 6, 4, 5, 1, 5, 1]
    k.dem('ump', 'uku', 'tuba', P[:6], 0, .22); k.choi('ken', m, 0, 1, 1., -.1); k.choi('xy', m, 0, 1, .6, .3); k.choi('kem', [(i, b - 2, d) for i, b, d in m], 0, 1, .5, .2); k.go('hanh', 0, 6, .28); k.b.go({'c': 'x...............', 'T': 'x...............', 'k': 'x...............'}, 24, 1, .8); [k.b.not_(ken, k.hz(b, q), 24, 2.4, .3) for b, q in ((0, 0), (2, 0), (4, 0), (0, 1))]; k.nhan('vut', [15.2, 23.2], .3); k.nhan('lap', [24], .3); return k.b.xong(1.4, .22), False
def sang_chuong():
    k = Khuc(120, 0, 'G', 'dur', 4, 2, False, 1.8); k.choi('mar', k.doc('1353A5 B_A_____'), 0, 1, 1.); k.choi('pizz', k.doc('1_5_1_ 5_1_____'), 0, 0, 1., -.3); k.choi('glo', k.doc('------ --A5C5E_'), 0, 1, .6, .3); k.nhan('vut', [0], .3); k.b.go({'k': 'x.......x.......', 'c': '................'}, 0, 1, .3); k.b.go({'c': '............x...', 'T': '............x...'}, 0, 1, .5); return k.b.xong(1.3, .24), False
def leo_thang():
    x = []
    for i, (kh, bpm, tr, l) in enumerate((('C', 112, 'ron', 'pizz'), ('D', 126, 'hai', 'kem'), ('E', 142, 'chay', 'ken'))):
        k = Khuc(bpm, .08 * (2 - i), kh, 'mix', 4, 4, False, .0); m = k.bam(k.doc('1-1-3--- 4-4-6--- 5-5-7-A- B_A_7_5_'), [1, 4, 5, 5]); k.dem(('ump', 'ump', 'chay')[i], ('pizz', 'pizz', 'ngat')[i], 'tuba', [1, 4, 5, 5], 0, .18 + .03 * i); k.choi(l, m, 0, 1, .8 + .12 * i, -.1); (k.choi('xy', m, 0, 1, .5, .3) if i else 0); k.go(tr, 0, 4, .2 + .05 * i); k.nhan('vut', [14.6], .15 + .06 * i); x.append(k.b.x * (.7 + .15 * i))
    y = np.concatenate(x + [trong(2.2)], 1); j = y.shape[1] - int(2.2 * SR); dat(y, trongDa(60, 1.2, .7, 1.7), j / SR, .9); [dat(y, ken(f, .7), j / SR, .35) for f in (165, 330, 415, 494)]; return vang(y, 1.2, .2, 7), False
def ket_phim():
    k = Khuc(100, .10, 'F', 'dur', 4, 9, False, 2.4); P = [1, 6, 4, 5, 3, 6, 2, 5, 1]; m = k.bam(k.doc('5_6_A___ 6_5_3___ 4_6_A_6_ 5_____4_ 3_5_7_A_ B_A_6___ 4_4_6_5_ 2_4_5_7_ A_______'), P)
    k.dem('rai', 'ghita', 'bass', P, 0, .24); k.dem('nen', 'day', None, P, 0, .12); k.choi('piano', m, 0, 1, .9, -.1); k.choi('sao', [x for x in m if x[0] >= 32], 0, 1, .6, .25); k.go('diu', 16, 4, .18); k.nhan('lap', [31.5, 33], .2); k.nhan('loxo', [35], .22); return k.b.xong(1.8, .28), False
def bai(ma):
    import json; R_ = {'NH001': mo_dau, 'NH002': sang_chuong, 'NH003': leo_thang, 'NH008': ket_phim}
    if ma in R_: return R_[ma]()
    if ma in CHUNG: return soan(CHUNG[ma])
    D = {d['ma']: d for d in json.loads((pathlib.Path(__file__).resolve().parents[3] / 'danh-muc-dai.json').read_text('utf8'))}; return soan(Q[int(D[ma]['phim'])])
