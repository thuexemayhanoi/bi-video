"""49 tiếng nền (lặp vòng 16 giây) ghép từ các lớp âm nhỏ."""
from ban import *
import soundfile as sf, pathlib
D = 16.0; LOI = pathlib.Path(__file__).with_name('loi')
_kho = {}
def loi(k, cao=0, he=1.):
    """đọc một mẩu giọng, đổi cao độ bằng nửa cung (đổi cả cỡ thanh quản)"""
    if (k, cao) not in _kho:
        x, _ = sf.read(LOI / f'{k}.ogg'); 
        if cao: from fractions import Fraction; q = Fraction(2 ** (-cao / 12)).limit_denominator(60); x = resample_poly(x, q.numerator, q.denominator)
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .12; _kho[(k, cao)] = x
    return _kho[(k, cao)]
class Nen:
    def __init__(s, sd, d=D): s.r = R(sd); s.sd = sd; s.d = d; s.x = trong(d); s.k = 0
    def _s(s): s.k += 1; return s.sd * 101 + s.k * 7
    def on(s, lo, hi, g, nhap=.0, chu=2, do=1.):
        """nền ồn trong dải lo-hi, nhấp nhô chậm"""
        y = np.vstack([nhieuVong(s.d, dai(lo, hi, do), s._s()) for _ in '12'])
        if nhap: t = T(s.d); y = y * (1 + nhap * (.6 * np.sin(PI2 * chu * t / s.d + s.r.uniform(0, 6)) + .4 * np.sin(PI2 * (chu * 2 + 1) * t / s.d + s.r.uniform(0, 6))))
        s.x += y * g; return s
    def gio(s, g=.03): return s.on(120, 700, g, .55, 2).on(500, 1800, g * .4, .7, 3)
    def rai(s, f, n, g, tan=.5, vang_=0, pan=.8):
        """rải n lần tiếng f(sd) vào vòng"""
        for i in range(n):
            y = f(s._s()); t = (i + s.r.uniform(0, 1) * tan * 1.6) / n * s.d; k = g * s.r.uniform(.45, 1)
            if vang_: y = vang(y, 1.4, vang_, s._s())
            dat(s.x, y, t % s.d, k, s.r.uniform(-pan, pan), True)
        return s
    def chim(s, n=7, g=.10, kieu=None): return s.rai(lambda q: chim(int(R(q).integers(0, 3)) if kieu is None else kieu, q), n, g, 1, .35)
    def de(s, g=.022, n=20): return s.rai(lambda q: deMen(.4, R(q).choice([4100, 4350, 4600])), n, g, .5)
    def ve(s, g=.02): x = veSau(s.d); s.x += np.vstack([x, np.roll(x, 2400)]) * g * 2.2; return s
    def ech(s, n=14, g=.10): return s.rai(ech, n, g, .8, .2)
    def nguoi(s, n=26, g=.35, xa=2600, cao=0, vang_=.35, ks='cho', tong=14):
        """tiếng người rì rầm: nhiều giọng chồng nhau, cắt cao cho có khoảng cách"""
        y = trong(s.d)
        for i in range(n): k = f'{ks}{int(s.r.integers(0, tong)):02d}'; dat(y, loi(k, cao + int(s.r.integers(-2, 3))), s.r.uniform(0, s.d), s.r.uniform(.4, 1), s.r.uniform(-.9, .9), True)
        y = np.vstack([locVong(c, 180, xa) for c in y]); s.x += vang(y, 1.1, vang_, s._s(), vong=True) * g; return s
    def xe(s, n=3, g=.14):
        """xe máy chạy qua xa xa"""
        def f(q):
            r = R(q); d = r.uniform(3.2, 5); e = duong(d, [(0, 0), (.5, 1), (1, 0)]) ** 1.6; f0 = duong(d, [(0, 92), (.45, 96), (.6, 82), (1, 78)]) * r.uniform(.85, 1.25); y = rang(f0, 26, .8) * (1 + .35 * np.sin(pha(f0 / 2))) + loc(R(q).standard_normal(len(f0)), 200, 1800) * .7
            return loc(y, 70, 1500) * e * .5
        return s.rai(f, n, g, .8, .1)
    def nuoc(s, g=.05, to=1.):
        """suối, vòi nước: nhiễu + bọt nước lách tách"""
        s.on(350 * to, 4200 * to, g * .55, .25, 5); return s.rai(lambda q: giot(R(q).uniform(420, 1500), R(q).uniform(.03, .08), R(q).uniform(1.3, 2.2)), 110, g * 1.5, 1.4)
    def song_(s, g=.10):
        t = T(s.d); e = (.5 + .5 * np.sin(PI2 * 2 * t / s.d - 1.2)) ** 2.4; e2 = (.5 + .5 * np.sin(PI2 * 2 * t / s.d - 2.3)) ** 1.5
        for c in range(2): s.x[c] += nhieuVong(s.d, dai(90, 900), s._s()) * g * (.25 + e) + nhieuVong(s.d, dai(1200, 7000), s._s()) * g * .5 * (.08 + e2)
        return s
    def quat(s, g=.03): t = T(s.d); m = 1 + .22 * np.sin(PI2 * round(11 * s.d) / s.d * t); s.x += np.vstack([nhieuVong(s.d, dai(90, 850), s._s()) * m * g for _ in '12']) + np.sin(PI2 * 100 * t) * g * .22; return s
    def dongho(s, g=.05): 
        for i in range(int(s.d)): dat(s.x, loc(moc(1900 if i % 2 else 1500, .06, [(1, 1, .03), (2.3, .5, .02)], 3, 1.), 700, 7000), i, g, .35, True)
        return s
    def cach(s, n=10, g=.06): return s.rai(lambda q: moc(R(q).uniform(1700, 3600), .5, [(1, 1, .4), (1.6, .6, .25), (2.7, .5, .2), (4.1, .3, .12)], q, .3), n, g, .9, .25)
    def ret(s, n=5, g=.05, f=(70, 160)): return s.rai(lambda q: cotket(q, R(q).uniform(.5, 1.1), *f), n, g, .9, .5)
    def u(s, f=60, g=.03, L=(1, .5, .3, .12)): t = T(s.d); f = round(f * s.d) / s.d; s.x += sum(a * np.sin(PI2 * f * (i + 1) * t) for i, a in enumerate(L)) * g; return s
    def xong(s, vang_=0, t60=1.2): return vang(s.x, t60, vang_, s._s(), vong=True) if vang_ else s.x
def locVong(x, lo, hi, bac=2):
    F = np.fft.rfft(x); f = np.maximum(np.fft.rfftfreq(len(x), 1 / SR), 1); return np.fft.irfft(F / np.sqrt(1 + (lo / f) ** (2 * bac)) / np.sqrt(1 + (f / hi) ** (2 * bac)), len(x))
def cotket(sd=0, d=.8, lo=70, hi=160):
    """cửa, sàn gỗ cọt kẹt: chuỗi xung ma sát qua hộp gỗ"""
    r = R(sd); f = duong(d, [(0, lo), (.4, r.uniform(lo, hi)), (.75, hi), (1, r.uniform(lo, hi))]); p = pha(f) / PI2; x = np.diff(np.floor(p), prepend=0) * r.uniform(.5, 1, len(p)); return cong_huong(x * 14, [(r.uniform(420, 620), 9, 1), (r.uniform(900, 1300), 12, .9), (r.uniform(1900, 2700), 14, .6)]) * hinh(len(f), .05, .15)
gay = lambda q: chim(3, q)
NEN = {
'Phố thị trấn': lambda s: s.on(80, 500, .035, .3).xe(4, .22).nguoi(12, .16, 1900).chim(4, .05).rai(lambda q: coi(.22), 2, .035).gio(.012),
'Phòng khách nhà Bi': lambda s: s.quat(.030).dongho(.05).chim(3, .03).on(90, 400, .012).xe(1, .05),
'Lớp học': lambda s: s.nguoi(20, .30, 3200, 5, .4, 'lop', 9).nguoi(10, .16, 2600, 6).rai(lambda q: go_(q, 260, .10), 8, .12, 1, .3).rai(lambda q: viet(q), 5, .05).chim(2, .03).quat(.012),
'Sân vườn nhà Bi': lambda s: s.gio(.018).chim(9, .11).rai(gay, 1, .10).rai(lambda q: gaMai(q), 3, .07).ve(.006),
'Phòng ngủ của Bi': lambda s: s.quat(.008).dongho(.085).de(.030, 14),
'Đường làng': lambda s: s.gio(.022).chim(8, .11).rai(gay, 2, .11).ve(.012).rai(lambda q: gaMai(q), 2, .05).xe(1, .06),
'Chợ': lambda s: s.nguoi(54, .42, 3600, 0, .25).cach(5, .05).xe(2, .12).rai(lambda q: gaMai(q), 3, .08).rai(lambda q: go_(q, 190, .12), 6, .12),
'Sân trường và cổng trường': lambda s: s.nguoi(34, .36, 3000, 6, .35, 'lop', 9).nguoi(16, .22, 2600, 7).chim(5, .07).gio(.014).rai(lambda q: trongDa(120, .25, .5), 5, .06),
'Bếp và bàn ăn nhà Bi': lambda s: s.on(2200, 9000, .020, .25, 5).rai(lambda q: lachTach(q), 60, .05, 1.4).cach(8, .07).rai(lambda q: giot(700, .07), 6, .06, 1, .2).quat(.010),
'Quảng trường': lambda s: s.nuoc(.045).nguoi(22, .20, 2400, 1).chim(5, .06).rai(gay, 2, .08).gio(.012),
'Nhà ông bà ở quê': lambda s: s.dongho(.045).rai(lambda q: gaMai(q), 4, .08).chim(6, .06).rai(lambda q: lachTach(q), 26, .035, 1.3).gio(.010).ret(2, .03),
'Nhà hàng xóm': lambda s: s.dongho(.05).quat(.018).nguoi(5, .10, 1100).rai(lambda q: gay(q), 1, .04).ret(2, .03),
'Sân bóng, sân thi đấu': lambda s: s.nguoi(40, .34, 3000, 2, .35).nguoi(12, .34, 3400, 2, .4, 'covu', 8).rai(lambda q: trongDa(95, .35, .7), 12, .13).rai(lambda q: tuyt(), 2, .05).gio(.012),
'Ngã tư đông xe': lambda s: s.on(60, 420, .06, .3, 3).xe(9, .30).rai(lambda q: coi(R(q).uniform(.12, .3), R(q).choice([390, 440, 520])), 5, .06).nguoi(6, .08, 1800),
'Rừng và rừng tre': lambda s: s.gio(.030).on(2500, 9000, .010, .8, 3).chim(9, .10).ve(.016).ret(6, .045, (50, 110)).rai(lambda q: chim(1, q), 3, .09, 1, .5),
'Bến sông và cầu gỗ': lambda s: s.nuoc(.030, .7).rai(lambda q: voNuoc(q), 12, .10, 1.2).ret(4, .04).chim(4, .06).gio(.014),
'Đồi núi, vách đá': lambda s: s.gio(.055).on(220, 520, .020, .9, 3, 3.).rai(lambda q: dieuHau(q), 2, .07, 1, .6).chim(3, .04),
'Bãi biển, làng chài': lambda s: s.song_(.085).gio(.012).rai(lambda q: haiAu(q), 4, .07, 1, .3).ret(2, .02),
'Hành lang trường': lambda s: (s.nguoi(18, .28, 1500, 6, .6, 'lop', 9).rai(lambda q: buoc(q, 'go'), 10, .10, .3).rai(lambda q: go_(q, 150, .2), 2, .08), s)[1],
'Hội trường trường học': lambda s: s.nguoi(30, .30, 2200, 4, .6).rai(lambda q: ho(q), 2, .06, 1, .5).ret(3, .03).on(80, 400, .015),
'Nhà phú hộ thời xưa': lambda s: s.nuoc(.008).chim(8, .13, 1).gio(.004).rai(lambda q: dong(520, 2.2, 1.6), 2, .03, 1, .3).rai(gay, 2, .06),
'Ngân hàng thị trấn': lambda s: s.quat(.020).nguoi(10, .12, 1700).rai(lambda q: xuGieo(q), 5, .06, 1, .2).rai(lambda q: giaySot(q), 5, .05).rai(lambda q: gloc(1318, .8), 1, .04),
'Trên mây': lambda s: s.gio(.020).on(900, 5000, .008, .7, 2).lapLanh(10, .05).demAm([392, 494, 587, 784], .020),
'Tiệm sửa xe của bố': lambda s: s.cach(3, .05).rai(lambda q: np.concatenate([bua(q + i) for i in range(3)]), 5, .30, .4, .12).rai(lambda q: banhCoc(q), 4, .10).on(80, 500, .015).xe(1, .10),
'Căn nhà cũ số 13': lambda s: s.gio(.028).on(300, 480, .016, .9, 3, 3.).ret(8, .10, (40, 120)).rai(lambda q: giot(620, .08), 5, .09, 1, .7).u(55, .012).rai(lambda q: chuotChay(q), 2, .05),
'Phố trên lưng rùa': lambda s: s.song_(.045).gio(.014).nguoi(9, .12, 2000).chim(4, .06).rai(lambda q: thoLon(q), 2, .10, .1).rai(lambda q: haiAu(q), 2, .04, 1, .3),
'Đồng ruộng': lambda s: s.gio(.022).ech(9, .20).ve(.010).chim(7, .09).rai(gay, 2, .10).rai(lambda q: trauO(q), 1, .06, 1, .4),
'Thế giới giấc mơ': lambda s: s.demAm([262, 330, 392, 494], .030).lapLanh(14, .06).on(500, 2600, .008, .8, 2).rai(lambda q: giot(500, .3, 2.4), 6, .05, 1, .6),
'Hồ và ao làng': lambda s: s.ech(16, .34).nuoc(.022, .7).de(.012, 14).chim(4, .06).rai(lambda q: voNuoc(q), 5, .09).gio(.010),
'Công viên, vườn hoa': lambda s: s.chim(9, .10).nguoi(12, .16, 2500, 6, .3, 'lop', 9).nuoc(.014).gio(.014).rai(gay, 2, .08),
'Sân khấu hội làng': lambda s: s.nguoi(42, .32, 3000, 1, .3).trongHoi(.11).rai(lambda q: dong(310, 1.6, 1.2), 4, .05).rai(lambda q: loi(f'cuoi{int(R(q).integers(0, 12)):02d}', 2), 5, .22, 1, .3),
'Quán bún của mẹ': lambda s: s.nguoi(16, .22, 2800).cach(12, .08).on(1800, 8000, .012, .3, 4).rai(lambda q: giot(R(q).uniform(260, 520), .06, 1.6), 70, .05, 1.4).xe(2, .09),
'Phòng tắm': lambda s: s.nuoc(.055, 1.3).rai(lambda q: giot(R(q).uniform(600, 1300), .07), 26, .08, 1.3, .5).on(120, 420, .010),
'Tiệm tạp hóa và kẹo': lambda s: s.quat(.016).nguoi(8, .14, 2600).rai(lambda q: giaySot(q), 7, .06).rai(lambda q: chuongGio(q), 2, .05).cach(4, .035).xe(1, .06),
'Cây đa, giếng nước, đình làng': lambda s: s.gio(.022).chim(9, .10).rai(lambda q: giot(480, .1, 2.0), 6, .10, 1, .7).rai(lambda q: dong(220, 4., 3.4), 1, .05, 1, .4).ve(.012).rai(gay, 2, .08),
'Văn phòng': lambda s: s.quat(.022).rai(lambda q: goPhim(q), 12, .07, .8).rai(lambda q: reo(.5), 1, .02).nguoi(5, .08, 1500).on(100, 600, .010),
'Mái nhà phố': lambda s: s.gio(.030).on(70, 420, .028, .3).xe(4, .10).chim(5, .07).rai(gay, 3, .10).rai(lambda q: phatVai(q), 6, .08),
'Trạm xá và nhà dưỡng lão': lambda s: s.quat(.016).rai(lambda q: song(1000, (1,), .10) * hinh(4800, .005, .02), 8, .022, .0).nguoi(5, .08, 1300).dongho(.03).rai(lambda q: buoc(q, 'dat'), 5, .05),
'Thư viện': lambda s: s.dongho(.04).rai(lambda q: giaySot(q), 7, .07).on(100, 500, .008).rai(lambda q: buoc(q, 'go'), 4, .04).rai(lambda q: ho(q), 1, .03, 1, .4),
'Làng tuyết': lambda s: s.gio(.048).on(1400, 6000, .008, .8, 2).rai(lambda q: chuongGio(q), 3, .05, 1, .4).rai(lambda q: buoc(q, 'tuyet'), 5, .08),
'Lò bánh mì': lambda s: s.on(80, 380, .045, .35, 5).rai(lambda q: lachTach(q), 80, .06, 1.4).rai(lambda q: go_(q, 140, .14), 5, .12).cach(3, .05).nguoi(3, .06, 1600),
'Quán net': lambda s: s.quat(.030).rai(lambda q: goPhim(q), 26, .09, 1.).rai(lambda q: choiDien(q), 9, .035, 1.).nguoi(6, .12, 2400, 2).rai(lambda q: loi(f'cuoi{int(R(q).integers(0, 12)):02d}', 2), 2, .10),
'Phủ quan thời xưa': lambda s: s.nguoi(12, .12, 1500, -1, .6).rai(lambda q: trongDa(62, 1.1, .4), 4, .16, .1, .3).gio(.010).rai(lambda q: dong(150, 3.4, 3.), 1, .06, .1, .3),
'Cung vua': lambda s: s.on(90, 420, .010).rai(lambda q: dong(196, 4.5, 4.), 2, .06, .2, .5).nuoc(.010).nguoi(6, .06, 1200, -1, .7).rai(lambda q: dayBat([294, 330, 392, 440][q % 4], 1.8, .4, sd=q), 8, .05, .5, .5),
'Ga đồ vật bị lãng quên': lambda s: s.gio(.020).on(90, 500, .018, .4).rai(lambda q: tauXa(q), 1, .10, .2, .4).dongho(.035).rai(lambda q: chuongGio(q), 2, .035, 1, .5).ret(3, .035),
'Quán trọ trên đồi': lambda s: s.on(90, 420, .028, .35, 5).rai(lambda q: lachTach(q), 70, .07, 1.4).gio(.018).de(.008, 8).ret(3, .04).nguoi(3, .05, 1300),
'Toa tàu đêm': lambda s: s.xinhXich(.12).on(45, 300, .03, .2, 8).ray(.05).rai(lambda q: tauXa(q), 1, .12, .3, .2),
'Trong xe buýt': lambda s: s.may(41, .11).on(70, 500, .045, .25, 4).nguoi(7, .12, 2000).rai(lambda q: hoiPhanh(q), 1, .05).rai(lambda q: cachRung(q), 8, .04),
'Trong đường cống': lambda s: s.nuoc(.06, .8).rai(lambda q: giot(R(q).uniform(380, 900), .10, 2.1), 16, .35, 1.2, .4).on(300, 3500, .02, .2, 3).u(48, .004),
}
VANG = {'Trong đường cống': (.55, 2.4), 'Hành lang trường': (.45, 1.8), 'Hội trường trường học': (.35, 1.9), 'Ngân hàng thị trấn': (.30, 1.5), 'Căn nhà cũ số 13': (.35, 1.8), 'Thư viện': (.25, 1.2), 'Phòng tắm': (.40, .9), 'Cung vua': (.40, 2.2), 'Phủ quan thời xưa': (.30, 1.4), 'Thế giới giấc mơ': (.45, 3.0), 'Trên mây': (.45, 3.0), 'Lớp học': (.18, .8)}
# ---- tiếng lẻ dùng trong nền ----
def go_(q, f=200, d=.12): return moc(f * R(q).uniform(.85, 1.2), d + .1, [(1, 1, .09), (2.3, .5, .05), (3.8, .3, .03)], q, .7)
def viet(q): r = R(q); n = int(1.1 * SR); e = np.repeat(np.interp(np.arange(0, 110), np.arange(0, 110, 11), r.uniform(.2, 1, 10)), n // 110 + 1)[:n]; return loc(r.standard_normal(n), 2400, 7500) * e * (1 + .5 * np.sin(PI2 * 9 * T(1.1))) * hinh(n, .02, .1) * .5
def lachTach(q): r = R(q); d = r.uniform(.006, .03); return loc(r.standard_normal(int(.05 * SR)), r.uniform(900, 3000), 9000) * tat(.05, d) * 1.4
def giaySot(q): r = R(q); n = int(.5 * SR); k = np.interp(np.arange(n), np.arange(0, n + 700, 700), r.uniform(0, 1, n // 700 + 2) ** 3); return loc(r.standard_normal(n), 1800, 9500) * k * hinh(n, .03, .2) * .9
def coi(d=.25, f=430): return sum(rang(np.full(int(d * SR), f * k), 14, .8) for k in (1, 1.26)) * hinh(int(d * SR), .01, .04) * .28
def gaMai(q): r = R(q); o = []; 
def gaMai(q):
    r = R(q); o = []
    for i in range(r.integers(2, 5)): d = .10; f = duong(d, [(0, 520), (.4, 760), (1, 430)]) * r.uniform(.9, 1.1); o += [cong_huong(rang(f, 14, .7) + .3 * r.standard_normal(len(f)), [(1100, 5, 1), (2300, 6, .7)]) * hinh(len(f), .01, .04), np.zeros(int(r.uniform(.05, .22) * SR))]
    d = .34; f = duong(d, [(0, 560), (.35, 940), (1, 620)]); o.append(cong_huong(rang(f, 14, .7) + .3 * r.standard_normal(len(f)), [(1200, 5, 1), (2400, 6, .7)]) * hinh(len(f), .03, .12)); return np.concatenate(o) * .55
def voNuoc(q): r = R(q); d = r.uniform(.35, .8); return (loc(r.standard_normal(int(d * SR)), 250, 1700) * duong(d, [(0, 0), (.3, 1), (1, 0)]) + sum(np.pad(giot(r.uniform(300, 800), .06), (int(r.uniform(0, d - .1) * SR), 0))[:int(d * SR)].copy() if False else 0 for _ in '1')) * .8
def dieuHau(q): d = 1.5; f = duong(d, [(0, 2500), (.15, 3100), (.6, 2700), (1, 1900)]); t = T(d); return (song(f, (1, .3, .1)) + .3 * loc(R(q).standard_normal(len(f)), 2200, 4500)) * hinh(len(f), .05, .5) * .4
def haiAu(q):
    r = R(q); o = []
    for i in range(r.integers(2, 5)): d = .30; f = duong(d, [(0, 900), (.3, 1650), (1, 1050)]) * r.uniform(.93, 1.05); o += [cong_huong(rang(f, 10, .7), [(1700, 4, 1), (3200, 5, .8)]) * hinh(len(f), .03, .1), np.zeros(int(.09 * SR))]
    return np.concatenate(o) * .5
def ho(q): r = R(q); a = [loc(r.standard_normal(int(.16 * SR)), 280, 2400) * tat(.16, .12) for _ in '12']; return np.concatenate([a[0], np.zeros(int(.12 * SR)), a[1]]) * 1.2
def xuGieo(q): r = R(q); y = np.zeros(int(.8 * SR)); 
def xuGieo(q):
    r = R(q); y = np.zeros(int(1.0 * SR)); t = 0
    for i in range(6): x = moc(r.uniform(3300, 4300), .5, [(1, 1, .4), (1.47, .7, .3), (2.1, .5, .2)], q + i, .3) * (.8 ** i); k = int(t * SR); y[k:k + len(x)] += x[:len(y) - k]; t += .13 * .72 ** i
    return y * .5
def banhCoc(q): return np.concatenate([moc(2100, .035, [(1, 1, .02), (1.8, .8, .015)], q + i, 1.) for i in range(12)]) * .7
def chuotChay(q): r = R(q); return np.concatenate([np.concatenate([loc(r.standard_normal(500), 1500, 6000) * np.linspace(1, 0, 500), np.zeros(int(r.uniform(.03, .06) * SR))]) for _ in range(12)]) * .8
def chuotKeu(q):
    r = R(q); return np.concatenate([np.concatenate([song(duong(.07, [(0, 4800), (.4, 6400), (1, 5200)]) * r.uniform(.9, 1.1), (1, .25)) * hinh(int(.07 * SR), .008, .02), np.zeros(int(r.uniform(.03, .1) * SR))]) for _ in range(r.integers(3, 6))]) * .4
def thoLon(q): d = 3.4; return loc(R(q).standard_normal(int(d * SR)), 90, 480) * duong(d, [(0, 0), (.4, 1), (.55, .25), (.8, .8), (1, 0)]) * 1.2
def trauO(q): return trau(2.0)
def trau(d=2.0, he=.72): f = duong(d, [(0, 95), (.25, 150), (.7, 138), (1, 88)]); return giong(f, [(0, 'm'), (.25, 'u'), (.55, 'o'), (.85, 'o'), (1, 'm')], he, .8, .05, 3) * hinh(len(f), .12, .4) * .35
def chuongGio(q): r = R(q); y = np.zeros(int(2.4 * SR)); 
def chuongGio(q):
    r = R(q); y = np.zeros(int(2.6 * SR)); 
    for i in range(5): x = gloc(r.choice([1568, 1760, 2093, 2349, 2637]), 1.4) * r.uniform(.4, 1); k = int(r.uniform(0, 1.1) * SR); y[k:k + len(x)] += x
    return y * .4
def goPhim(q): r = R(q); return np.concatenate([np.concatenate([loc(r.standard_normal(700), 1400, 7000) * np.exp(-np.arange(700) / 110) * r.uniform(.5, 1), np.zeros(int(r.uniform(.05, .16) * SR))]) for _ in range(r.integers(4, 10))])
def reo(d=1.): t = T(d); return (np.sin(PI2 * 1100 * t) + np.sin(PI2 * 1400 * t)) * (np.sin(PI2 * 20 * t) > 0) * hinh(len(t), .01, .05) * .3
def phatVai(q): r = R(q); return np.concatenate([loc(r.standard_normal(int(.09 * SR)), 180, 2200) * tat(.09, .07) * r.uniform(.5, 1) for _ in range(4)])
def choiDien(q): r = R(q); return np.concatenate([np.sign(np.sin(PI2 * f * T(.07))) * hinh(int(.07 * SR), .003, .03) * .25 for f in r.choice([523, 659, 784, 1047, 1319], 4)])
def tauXa(q): d = 2.6; e = duong(d, [(0, 0), (.1, 1), (.42, .9), (.5, .05), (.58, 1), (.9, .9), (1, 0)]); return sum(rang(np.full(int(d * SR), f), 9, 1.1) for f in (311, 370, 466)) * e * .16
def hoiPhanh(q): d = .9; return loc(R(q).standard_normal(int(d * SR)), 1800, 9000) * tat(d, .7, .01) * 1.2
def cachRung(q): r = R(q); return np.concatenate([moc(r.uniform(900, 1800), .05, [(1, 1, .03), (2.2, .6, .02)], q + i, .9) * r.uniform(.3, 1) for i in range(5)])
def tuyt(d=.5): t = T(d); return np.sin(pha(2900 + 130 * np.sign(np.sin(PI2 * 34 * t)))) * hinh(len(t), .02, .05) * .5
def buoc(q, san='go', n=1):
    r = R(q); 
    if san == 'go': return moc(r.uniform(130, 170), .22, [(1, 1, .10), (2.1, .6, .06), (4.3, .35, .03)], q, .8)
    if san == 'tuyet': x = loc(r.standard_normal(int(.24 * SR)), 900, 5200); k = np.repeat(r.uniform(0, 1, 80) ** 2, len(x) // 80 + 1)[:len(x)]; return x * k * hinh(len(x), .02, .1) * 1.5
    x = loc(r.standard_normal(int(.17 * SR)), 180, 2600); return (x * tat(.17, .11, .004) + .8 * np.sin(PI2 * 85 * T(.17)) * tat(.17, .08)) * .9
def bua(q): r = R(q); x = moc(r.uniform(2100, 2500), .34, [(1, 1, .09), (1.34, .8, .07), (1.92, .7, .05), (2.7, .5, .04), (.31, .8, .05)], q, 2.2); return x
def _tim(): import tim; return tim
def ech(q=0): t = _tim(); return t.ech2_(t.P('ếch2'), q)
def gaMai(q=0): t = _tim(); x = t.gm_({**t.P('gà mái'), 'f': t.P('gà mái')['f'] * R(q).uniform(.9, 1.1)}); a = int(R(q).integers(0, 3) * .3 * SR); return x[:, a:a + int(1.1 * SR)].mean(0) * hinh(int(1.1 * SR), .01, .15)[:x[:, a:a + int(1.1 * SR)].shape[1]] * 1.4
def buoc(q, san='go', n=1):
    if san == 'tuyet': r = R(q); x = loc(r.standard_normal(int(.24 * SR)), 900, 5200); k = np.repeat(r.uniform(0, 1, 80) ** 2, len(x) // 80 + 1)[:len(x)]; return x * k * hinh(len(x), .02, .1) * 1.5
    t = _tim(); return t.buoc_(t.P('bước gỗ' if san == 'go' else 'bước đất'), q)
def veSau(d): t = _tim(); p = t.P('ve'); n = int(d * SR); tt = T(d); x = nhieuVong(d, lambda f: ((f > p['f'] * (1 - p['rong'])) & (f < p['f'] * (1 + p['rong']))) * 1., 5); am = round(p['am'] * d) / d; fo = round(p['f'] * d) / d; return (p['on'] * x * .3 + p['th'] * np.sin(PI2 * fo * tt)) * (1 - p['s'] + p['s'] * np.sin(PI2 * am * tt)) * (.6 + .4 * np.sin(PI2 * 3 * tt / d))
# ---- lớp bổ sung cho Nen ----
def _lap(s, n, g): return s.rai(lambda q: gloc(R(q).choice([1568, 1760, 2093, 2349, 2637, 3136]), 1.6), n, g, 1.2, .6)
def _dem(s, F, g):
    t = T(s.d)
    for i, f in enumerate(F):
        f = round(f * s.d) / s.d; e = .55 + .45 * np.sin(PI2 * (1 + i % 3) * t / s.d + i * 1.7)
        for c in range(2): s.x[c] += (np.sin(PI2 * f * t + c) + .35 * np.sin(PI2 * round((f + .4) * s.d) / s.d * t) + .2 * np.sin(PI2 * 2 * f * t)) * e * g
    return s
def _ray(s, g):
    for i in range(16):
        for a, k in ((0, 1), (.16, .7)): dat(s.x, moc(88, .35, [(1, 1, .16), (2.4, .7, .08), (6.1, .5, .05), (11, .3, .03)], i, .9), i + a, g * k, -.15 if i % 2 else .15, True)
    return s
def _xinh(s, g, cu=.125, lo=200, hi=2500, t=.1):
    """đầu máy hơi nước xình xịch"""
    for i in range(int(s.d / cu)): dat(s.x, np.vstack([loc(R(i * 3 + c).standard_normal(int(cu * 1.6 * SR)), lo, hi) * tat(cu * 1.6, t, .02) for c in (0, 1)]), i * cu, g * (1 if i % 4 == 0 else .72 if i % 2 == 0 else .55) * R(i).uniform(.9, 1.1), 0, True)
    return s
def _may(s, f, g):
    t = T(s.d); f = round(f * s.d) / s.d; y = sum(np.sin(PI2 * f * k * t + k * k) / k ** .75 for k in range(1, 22)) * (1 + .3 * np.sin(PI2 * f / 2 * t)); s.x += locVong(y, 40, 900) * g; return s
def _hoi(s, g):
    for i, (t, k) in enumerate([(b * .5 + o, v) for b in range(32) for o, v in (((0, 1), (.25, .5)) if b % 4 != 3 else ((0, 1), (.125, .6), (.25, .8), (.375, .6)))]): dat(s.x, trongDa(105, .4, .6), t, g * k, .1, True)
    return s
Nen.lapLanh, Nen.demAm, Nen.ray, Nen.may, Nen.trongHoi, Nen.xinhXich = _lap, _dem, _ray, _may, _hoi, _xinh
def lam(ten, sd):
    s = Nen(sd); NEN[ten](s); v = VANG.get(ten); return s.xong(*v) if v else s.x
