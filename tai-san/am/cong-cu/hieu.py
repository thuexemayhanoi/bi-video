"""47 tiếng hiệu ứng, 24 tiếng con vật, 32 tiếng động dùng chung."""
from ban import *
from nen import *
import nen as N, tim
from tim import lay
def tron(d, *L):
    """trộn các lớp [(tiếng, giây, độ lớn, lệch trái phải)]"""
    y = trong(d)
    for x, t, g, *p in L: dat(y, x, t, g, p[0] if p else 0)
    return y
def lap(f, n, d, g=1, tu=0., sd=0, pan=.5, deu=False):
    r = R(sd); return [(f(sd * 50 + i), (tu + i / n * (d - tu - .25)) if deu else r.uniform(tu, d - .3), g * r.uniform(.5, 1), r.uniform(-pan, pan)) for i in range(n)]
def len_(F, b, nc=gloc, d=1.2, g=.4): return [(nc(f, d), i * b, g, (i % 3 - 1) * .4) for i, f in enumerate(F)]
def tram(d=1., f=48, g=1.): return trongDa(f, d, .3, 2.2) * g
def lua(d, sd=0, g=1.):
    x = nhieu(d, sd, 'nau') * 1.1 + loc(nhieu(d, sd + 1), 200, 1400) * .8; k = np.interp(T(d), np.arange(0, d + .1, .07), R(sd).uniform(.5, 1, int(d / .07) + 3)[:len(np.arange(0, d + .1, .07))]); return tron(d, (loc(x, 60, 2600) * k, 0, .9), *lap(lachTach, int(26 * d), d, .8, 0, sd + 3))
def mua_(d, sd=0, g=1.): return tron(d, (np.vstack([loc(nhieu(d, sd + c), 900, 9000) for c in '12'.encode()]) * .9, 0, 1), *lap(lambda q: giot(R(q).uniform(900, 2600), .03, 1.6), int(40 * d), d, .22, 0, sd + 3, .9))
def sam(d=3., sd=0): r = R(sd); x = loc(nhieu(d, sd, 'nau'), 28, 420) * 3; e = tat(d, d * .9, .01) * (1 + .7 * np.interp(T(d), np.linspace(0, d, 26), r.uniform(-1, 1, 26))); y = loc(nhieu(.5, sd + 1), 900, 9000) * tat(.5, .16, .001) * 3; return tron(d, (x * e, .05, 1.), (y, 0, .7))
GAM = {'dô': [523, 659, 784, 1047, 1319, 1568, 2093], 'ngũ': [523, 587, 659, 784, 880, 1047, 1175, 1319, 1568]}
HU = {
'Phát sáng': lambda: vang(tron(2.0, *len_(GAM['dô'], .06, gloc, 1.5, .33), (vut(1.4, 1200, 6500, 2, .55) * .5, 0, .5), (song(duong(1.6, [(0, 523), (1, 1047)]), (1, .3)) * hinh(int(1.6 * SR), .5, .7), 0, .12)), 1.6, .4),
'Sóng âm nhìn thấy được': lambda: tron(1.6, *[(song(300 + 60 * np.sin(PI2 * 11 * T(.32)), (1, .5, .3)) * hinh(int(.32 * SR), .02, .15), i * .3, .55 * .8 ** i, (-1) ** i * .4) for i in range(5)]),
'Chữ nổi 3D': lambda: tron(1.0, (vut(.22, 500, 3500, 1.4, .8), 0, .9), (tram(.6, 60), .18, 1.), (moc(520, .5, [(1, 1, .3), (2.7, .5, .15), (5.1, .3, .08)], 1, .8), .18, .5), (chuong(1047, .8), .2, .25)),
'Mưa': lambda: mua_(6., 11),
'Nước chảy, nước bắn': lambda: tron(3., (loc(nhieu(3., 4), 400, 5200) * hinh(3 * SR, .08, .6), 0, .55), *lap(lambda q: giot(R(q).uniform(350, 1500), R(q).uniform(.03, .1)), 46, 3., .55, 0, 5), (loc(nhieu(.5, 9), 300, 5000) * tat(.5, .4, .01) * 2, .3, .9)),
'Phình to, cao lên': lambda: tron(1.5, (song(duong(1.2, [(0, 130), (.8, 420), (1, 390)]) * (1 + .03 * np.sin(PI2 * 13 * T(1.2))), (1, .7, .5, .35, .2)) * hinh(int(1.2 * SR), .06, .2), 0, .42), (cotket(5, 1.0, 90, 260), .1, .35), (loxo(.4, 260, 11), 1.05, .5)),
'Thời gian tua nhanh, quay ngược': lambda: tron(2.2, *[(moc(1900 if i % 2 else 1450, .05, [(1, 1, .03), (2.3, .5, .02)], 3, 1.), 2.0 * (1 - .9 ** i) / (1 - .9 ** 26), .5) for i in range(26)], ((vut(2.0, 300, 5200, 2.2, .85) * 1.2), 0, .8), (song(duong(2.0, [(0, 900), (.5, 300), (1, 1800)]), (1, .2)) * hinh(2 * SR, .1, .1), 0, .10)),
'Đèn bật tắt, tia điện': lambda: tron(1.6, (moc(2400, .05, [(1, 1, .02), (1.7, .8, .02)], 1, 1.4), 0, .9), *[(loc(nhieu(d, 5 + i), 1500, 12000) * (np.sin(PI2 * 100 * T(d)) > .2) * hinh(int(d * SR), .002, .03) * 2, t, .7, p) for i, (t, d, p) in enumerate([(.15, .12, -.4), (.36, .22, .4), (.72, .08, 0), (.9, .36, -.2)])], (rang(np.full(int(1.3 * SR), 100.), 30, .6) * hinh(int(1.3 * SR), .05, .3), .2, .05), (moc(2000, .05, [(1, 1, .02), (1.7, .8, .02)], 2, 1.4), 1.45, .8)),
'Gió thổi': lambda: tron(4., (np.vstack([cong_huong(nhieu(4., 3 + c), [(duong(4., [(0, 300), (.3, 700), (.55, 420), (.8, 820), (1, 300)]), 2.2, 1.6), (duong(4., [(0, 700), (.35, 1500), (.6, 900), (.8, 1700), (1, 600)]), 5, .5)]) for c in (0, 1)]) * duong(4., [(0, 0), (.3, 1), (.55, .55), (.8, 1), (1, 0)]), 0, 1.4)),
'Sương mù': lambda: vang(tron(4., (loc(nhieu(4., 7), 200, 900) * duong(4., [(0, 0), (.5, 1), (1, 0)]), 0, .7), *[(song(f, (1, .2), 4.) * duong(4., [(0, 0), (.5, 1), (1, 0)]), 0, .13, p) for f, p in ((220, -.5), (261.6, .5), (329.6, 0), (222, .3))]), 2.4, .5),
'Khói và mùi': lambda: tron(2.4, (loc(nhieu(2.4, 4), 1500, 7000) * duong(2.4, [(0, 0), (.2, 1), (1, 0)]), 0, .35), (song(duong(2.0, [(0, 520), (.25, 640), (.5, 540), (.75, 700), (1, 600)]) * (1 + .02 * np.sin(PI2 * 6 * T(2.))), (1, .25, .08)) * hinh(2 * SR, .2, .5), .2, .30), *lap(lambda q: giot(R(q).uniform(240, 460), .08, 1.5), 9, 2.2, .4, 0, 5)),
'Đổi màu lan dần': lambda: vang(tron(2.4, *[(marimba(f, .7), i * .11, .42, i / 8 - .8) for i, f in enumerate([262, 294, 330, 392, 440, 523, 587, 659, 784, 880, 1047, 1175, 1319, 1568])], (vut(1.8, 400, 6000, 2.4, .8), 0, .35)), 1.4, .3),
'Tiền xu bay': lambda: tron(2., (moc(1976, .12, [(1, 1, .1), (2, .4, .05)], 1, .1), 0, .35), (moc(2637, .6, [(1, 1, .5), (2, .4, .2)], 1, .1), .08, .35), *lap(xuGieo, 9, 1.4, .45, .15, 7, .7)),
'Người lơ lửng bay': lambda: vang(tron(2.8, (song(duong(2.6, [(0, 330), (.3, 520), (.6, 470), (1, 700)]) * (1 + .025 * np.sin(PI2 * 5.5 * T(2.6))), (1, .12, .05)) * hinh(int(2.6 * SR), .25, .7), 0, .38), (vut(2.4, 500, 1500, 1.6, .5), 0, .5), *len_([1047, 1319, 1568, 2093], .35, gloc, 1.2, .14)), 1.8, .4),
'Chữ Z ngủ': lambda: tron(4.6, (lay('ngáy'), 0, 1.), (giot(520, .16, 1.7), 1.5, .2, .3), (giot(520, .16, 1.7), 3.4, .2, .3)),
'Lá rơi': lambda: lay('lá'),
'Lửa nhỏ và lửa lớn': lambda: lua(5., 21) * np.interp(T(5.), [0, .2, 2.2, 3.2, 4.6, 5], [0, .4, .5, 1.1, 1.1, 0]),
'Mọc rễ, mọc cây, mọc tóc': lambda: tron(2., (cotket(3, 1.6, 60, 230), 0, .7), (song(duong(1.5, [(0, 180), (1, 760)]), (1, .5, .25)) * hinh(int(1.5 * SR), .08, .15) * (1 + .4 * np.sin(PI2 * 14 * T(1.5))), .05, .22), *[(giot(500 + i * 130, .06, 1.6), .25 + i * .2, .55, (-1) ** i * .4) for i in range(7)]),
'Pháo hoa, pháo giấy': lambda: tron(4.6, (song(duong(.8, [(0, 700), (1, 2300)]), (1, .2)) * hinh(int(.8 * SR), .1, .1) + vut(.8, 800, 4000, 3, .7) * .6, 0, .16), (lay('pháo'), .75, 1.)),
'Biến hình': lambda: vang(tron(1.8, (song(duong(.7, [(0, 300), (1, 1500)]) * (1 + .1 * np.sin(PI2 * 22 * T(.7))), (1, .4, .2)) * hinh(int(.7 * SR), .05, .05), 0, .3), (loc(nhieu(.5, 3), 200, 4000) * tat(.5, .35, .003) * 2.4, .7, 1.), (tram(.4, 90), .7, .6), *[(a, b + .75, c, d) for a, b, c, d in len_([1047, 1319, 1568, 2093, 2637], .06, gloc, 1., .3)]), 1.2, .3),
'Mây chuyển động': lambda: tron(4., (np.vstack([loc(nhieu(4., 5 + c), 150, 1000) for c in (0, 1)]) * duong(4., [(0, 0), (.5, 1), (1, 0)]), 0, .8), *[(song(f, (1, .15), 3.6) * hinh(int(3.6 * SR), 1.2, 1.4), .2, .10, p) for f, p in ((392, -.4), (494, .4), (587, 0))]),
'Mặt đất rung, gập, dịch chuyển': lambda: tron(3., (loc(nhieu(3., 8, 'nau'), 26, 170) * 3.2 * (1 + .5 * np.sin(PI2 * 9 * T(3.))) * duong(3., [(0, 0), (.15, 1), (.7, 1), (1, 0)]), 0, 1.), *lap(lambda q: moc(R(q).uniform(110, 260), .25, [(1, 1, .1), (2.6, .7, .06), (5.3, .4, .04)], q, 1.2), 16, 2.6, .5, .1, 9), (cotket(9, 1.8, 30, 90), .4, .5)),
'Cái bóng tự cử động': lambda: vang(tron(2.4, (vut(1.0, 1600, 260, 2.4, .4), 0, .7), (song(duong(1.8, [(0, 196), (.4, 185), (.7, 233), (1, 175)]) * (1 + .02 * np.sin(PI2 * 4 * T(1.8))), (1, .3, .5, .1, .3)) * hinh(int(1.8 * SR), .2, .5), .2, .30), *[(dayBat(f, .5, .3, .3), .5 + i * .22, .55) for i, f in enumerate([147, 139, 147, 175])]), 1.2, .35),
'Nặng trĩu, lún xuống đất': lambda: tron(1.8, (song(duong(.5, [(0, 600), (1, 160)]), (1, .3)) * hinh(int(.5 * SR), .02, .04), 0, .35), (tram(1.2, 42, 1.3), .5, 1.2), (loc(nhieu(.8, 2), 90, 900) * tat(.8, .5, .003) * 2.4, .5, .9), (cotket(4, .8, 40, 90), .75, .5)),
'Cầu vồng': lambda: vang(tron(2.8, *[(harp(f), i * .075, .5, i / 10 - .8) for i, f in enumerate([262, 294, 330, 392, 440, 523, 587, 659, 784, 880, 1047, 1175, 1319, 1568, 1760, 2093])], *len_([2093, 2637, 3136], .12, gloc, 1.2, .0)), 1.8, .35),
'Kẹo, quà rơi từ trời': lambda: tron(2.8, *lap(lambda q: go_(q, R(q).uniform(420, 900), .06), 24, 2.6, .7, 0, 5, .8), *lap(lambda q: xylo(R(q).choice([784, 880, 1047, 1175, 1319, 1568]), .5), 13, 2.6, .35, 0, 7, .8), (vut(.6, 3000, 900, 2, .3), 0, .3)),
'Tuyết rơi': lambda: vang(tron(4., (loc(nhieu(4., 2), 1800, 8000) * duong(4., [(0, 0), (.4, 1), (1, 0)]), 0, .13), *lap(lambda q: gloc(R(q).choice([1760, 2093, 2349, 2637, 3136, 3520]), 1.4), 13, 3.4, .26, 0, 4, .9)), 2.6, .5),
'Vật nảy tưng tưng': lambda: tron(2.2, *[(loxo(.42 * .86 ** i, 170 * 1.09 ** i, 12), t, .9 * .82 ** i, (i % 3 - 1) * .2) for i, t in enumerate([0, .55, .98, 1.30, 1.53, 1.70])]),
'Bong bóng xà phòng': lambda: tron(2.6, *lap(lambda q: giot(R(q).uniform(380, 1300), R(q).uniform(.07, .15), 1.9), 15, 2.4, .7, 0, 3, .8), *[(loc(nhieu(.02, i), 1800, 9000) * np.linspace(1, 0, 960) * 2, .9 + i * .55, .5, (-1) ** i * .5) for i in range(3)]),
'Gió bão cuốn': lambda: lay('bão'),
'Đồ vật tự cử động': lambda: tron(2.4, *[(go_(i, [180, 320, 240, 420][i % 4], .08), i * .15 + (.03 if i % 2 else 0), .8, (i % 3 - 1) * .5) for i in range(14)], *[(xylo(f, .5), i * .30, .30) for i, f in enumerate([523, 659, 587, 784, 659, 880, 784])]),
'Trăng sao, bầu trời đêm động': lambda: vang(tron(4., *[(song(f, (1, .2, .06), 3.8) * hinh(int(3.8 * SR), 1.2, 1.6), 0, .14, p) for f, p in ((262, -.5), (330, .5), (392, 0), (494, .3))], *lap(lambda q: gloc(R(q).choice([1568, 2093, 2349, 3136]), 1.6), 9, 3.2, .24, .2, 6, .9), (song(duong(.8, [(0, 3400), (1, 1200)]), (1, .1)) * hinh(int(.8 * SR), .05, .5), 1.6, .14, .5)), 2.8, .5),
'Thời gian đứng lại': lambda: vang(tron(2.6, *[(moc(1900 if i % 2 else 1450, .06, [(1, 1, .03), (2.3, .5, .02)], 3, 1.), i * .2, .55) for i in range(4)], (song(duong(1.0, [(0, 700), (.3, 420), (1, 60)]), (1, .5, .3)) * hinh(SR, .01, .3), .8, .5), (tram(1.0, 40), .85, .9), (song(duong(1.6, [(0, 1200), (1, 1190)]), (1,)) * hinh(int(1.6 * SR), .4, .9), .9, .05)), 2., .35),
'Thu nhỏ': lambda: tron(1.3, (song(duong(1.0, [(0, 420), (1, 1900)]) * (1 + .06 * np.sin(PI2 * 16 * T(1.))), (1, .4, .15)) * hinh(SR, .02, .15) * np.linspace(1, .5, SR), 0, .45), (giot(1500, .09, 1.7), 1.02, .8)),
'Nứt vỡ': lambda: tron(2.3, *[(loc(nhieu(.04, i), 1500, 9000) * tat(.04, .025, .0005) * 3, t, .35) for i, t in enumerate([0, .11, .19])], (lay('nứt'), .27, 1.)),
'Nhìn xuyên vật': lambda: tron(1.8, (song(duong(1.5, [(0, 500), (.5, 1400), (1, 600)]) * (1 + .015 * np.sin(PI2 * 40 * T(1.5))), (1, .3, .2, .1)) * hinh(int(1.5 * SR), .1, .2), 0, .28), (rang(np.full(int(1.6 * SR), 120.), 24, .8) * hinh(int(1.6 * SR), .1, .3), 0, .07), *[(np.sin(PI2 * 1760 * T(.06)) * hinh(2880, .004, .02), i * .25, .22, (-1) ** i * .4) for i in range(6)]),
'Khung cảnh mờ như mơ': lambda: vang(tron(3.6, *[(harp(f), i * .11, .42, (i % 5 - 2) * .35) for i, f in enumerate([330, 392, 494, 587, 740, 659, 587, 494, 587, 740, 880, 988, 1175])], *[(song(f, (1, .2), 3.4) * hinh(int(3.4 * SR), .8, 1.4), 0, .09) for f in (247, 330, 415)]), 2.8, .55),
'Biến mất rồi hiện ra': lambda: vang(tron(2.2, (vut(.5, 700, 6500, 2.2, .85), 0, .8), (giot(900, .08, 2.2), .48, .6), (vut(.5, 6500, 700, 2.2, .15), 1.25, .8), (tram(.35, 95), 1.30, .5), (chuong(1319, .8), 1.32, .22)), 1., .25),
'Vệt tốc độ': lambda: tron(.9, (vut(.7, 380, 3800, 1.3, .55), 0, 1.2, -.3), (vut(.6, 900, 6000, 2.5, .6), .06, .6, .4)),
'Sấm chớp': lambda: lay('sấm'),
'Mặt gương, mặt nước phản chiếu': lambda: vang(tron(2.8, *[(giot(f, .16, 1.35), t, .55, p) for f, t, p in ((620, 0, -.4), (780, .5, .4), (520, 1.15, 0), (900, 1.6, .5))], *len_([1175, 1480, 1760, 2349], .16, gloc, 1.6, .16)), 2.4, .55),
'Cát chảy': lambda: tron(3., (loc(nhieu(3., 6), 2600, 11000) * hinh(3 * SR, .2, .5) * (1 + .15 * np.interp(T(3.), np.linspace(0, 3, 90), R(4).uniform(-1, 1, 90))), 0, .75)),
'Dây ánh sáng': lambda: vang(tron(2.2, (song(duong(1.8, [(0, 500), (.5, 1050), (1, 1568)]) * (1 + .02 * np.sin(PI2 * 7 * T(1.8))), (1, .4, .25, .12)) * hinh(int(1.8 * SR), .2, .4), 0, .22), (vut(1.8, 1500, 7000, 3, .7), 0, .4), *len_([1568, 1760, 2093, 2349, 2637, 3136], .22, gloc, 1.2, .18)), 1.6, .4),
'Hoa nở, hoa héo': lambda: vang(tron(3.2, *[(marimba(f, .7), i * .09, .42) for i, f in enumerate([523, 659, 784, 1047, 1319])], (song(duong(.6, [(0, 420), (1, 900)]), (1, .2)) * hinh(int(.6 * SR), .1, .2), 0, .18), *[(song(duong(.34, [(0, f), (1, f * .92)]), (1, .5, .3, .2)) * hinh(int(.34 * SR), .03, .1), 1.6 + i * .36, .26) for i, f in enumerate([392, 370, 349, 311])]), 1.2, .25),
'Bụi tung': lambda: tron(1.1, (tram(.5, 70), 0, .8), (loc(nhieu(.9, 4), 250, 3600) * tat(.9, .55, .008) * 2.2, .01, .9)),
'Mưa đá': lambda: lay('mưa đá'),
'Nắng chói': lambda: vang(tron(2.4, (song(1568, (1, .3, .1), 2.) * hinh(2 * SR, .25, 1.2), 0, .14), *len_([1047, 1319, 1568, 2093], .05, gloc, 1.8, .26), (vut(1.6, 2500, 8000, 2.5, .3), 0, .28), *[(N.deMen(.35, 5200), .5 + i * .42, .10) for i in range(4)]), 1.8, .4),
}
def harp(f): return dayBat(f, 1.6, .35, 1.4)
def ngay(d=1.5, sd=0): f = duong(d, [(0, 62), (.5, 78), (1, 55)]); p = pha(f) / PI2; x = np.diff(np.floor(p), prepend=0) * 9 + R(sd).standard_normal(len(p)) * .25; return cong_huong(x, [(280, 4, 1), (760, 6, .8), (1650, 7, .5)]) * duong(d, [(0, 0), (.35, 1), (.8, .8), (1, 0)]) * .55
def meo(d=.75, he=1.55, f=(520, 760, 700, 430), hoi=.02): q = duong(d, [(0, f[0]), (.3, f[1]), (.6, f[2]), (1, f[3])]); return giong(q, [(0, 'i'), (.28, 'e'), (.55, 'a'), (1, 'u')], he, .85, hoi, 4) * hinh(len(q), .05, .18) * .4
def cho(d=.17, f=430, sd=0): q = duong(d, [(0, f * .8), (.25, f * 1.25), (1, f * .55)]); r = R(sd); x = rang(q, 24, .55) + r.standard_normal(len(q)) * .9; return cong_huong(x, [(620, 3, 1), (1250, 4, .9), (2500, 5, .5)]) * tat(d, .16, .006) * .55
def gaTrong():
    o = trong(2.6)
    for t, d, f1, f2, g in [(0, .20, 430, 560, .7), (.26, .16, 560, 640, .8), (.46, .34, 700, 860, .95), (.86, 1.15, 820, 520, 1.)]:
        q = duong(d, [(0, f1), (.25, f2 if f2 > f1 else f1 * 1.05), (.7, max(f1, f2)), (1, f2 * .88)]); r = R(int(t * 99)); x = rang(q, 18, .55) * (1 + .25 * np.sin(PI2 * 62 * T(d))) + .35 * r.standard_normal(len(q)); dat(o, cong_huong(x, [(1050, 4, 1), (1900, 5, .9), (3000, 6, .7)]) * hinh(len(q), .025, .10), t, g * .5)
    return o
def vit(sd=0, d=.19): q = duong(d, [(0, 250), (.3, 290), (1, 205)]) * R(sd).uniform(.94, 1.06); x = rang(q, 30, .35) * (1 + .5 * np.sin(PI2 * 48 * T(d))); return cong_huong(x, [(1050, 5, 1), (1650, 7, .9), (2900, 7, .5)]) * hinh(len(q), .012, .06) * .42
def qua(sd=0, d=.34): q = duong(d, [(0, 470), (.25, 560), (1, 420)]) * R(sd).uniform(.95, 1.05); x = rang(q, 20, .3) * (1 + .8 * np.sin(PI2 * 78 * T(d))) + R(sd).standard_normal(len(q)) * 1.1; return cong_huong(x, [(1150, 3.2, 1), (1900, 4, .9), (3200, 5, .5)]) * hinh(len(q), .02, .08) * .38
def soi(): d = 3.2; q = duong(d, [(0, 260), (.16, 520), (.3, 620), (.72, 590), (1, 330)]) * (1 + .010 * np.sin(PI2 * 5 * T(d))); return song(q, (1, .55, .22, .10, .05)) * hinh(len(q), .2, .7) * .6 + loc(R(3).standard_normal(len(q)), 400, 1800) * hinh(len(q), .3, .7) * .02
def cao(sd=0): d = .30; q = duong(d, [(0, 760), (.3, 1150), (1, 700)]) * R(sd).uniform(.94, 1.06); return cong_huong(rang(q, 14, .6) + R(sd).standard_normal(len(q)) * .8, [(1300, 3, 1), (2500, 4, .8)]) * hinh(len(q), .01, .12) * .5
def ong(d=3.): t = T(d); q = 225 * (1 + .05 * np.sin(PI2 * .9 * t) + .02 * np.sin(PI2 * 7 * t)); return np.vstack([rang(q, 26, .8) * (.4 + .6 * np.sin(np.pi * t / d) ** 1.4) * g for g in (.5 + .4 * np.sin(PI2 * .5 * t), .5 - .4 * np.sin(PI2 * .5 * t))]) * .28
def nvLa(k, cao, *them, v=1.2, g=1.): x = N.loi(k, cao) * 3.4; d = len(x) / SR + .8; return vang(tron(d, (x, .1, g), *them), v, .28)
CV = {
'Mèo mướp': lambda: tron(2.4, (lay('mèo'), 0, 1.), (lay('mèo', f=tim.P('mèo')['f'] * 1.1, d=tim.P('mèo')['d'] * .8), 1.25, .85)),
'Đàn chuột': lambda: lay('chuột'),
'Rùa khổng lồ': lambda: nvLa('rua', -9, (thoLon(3), 0, .5), (tram(1.2, 38), 0, .5)),
'Tương, chó của Bi': lambda: lay('chó2'),
'Cá': lambda: tron(1.6, *[(giot(f, .11, 1.8), t, .8) for f, t in ((330, 0), (420, .22), (520, .40), (360, .95))], (voNuoc(4), .5, .4)),
'Chim sẻ': lambda: tron(2.6, (chim(0, 3), 0, 1.), (chim(0, 8), .9, .9, .4), (chim(0, 12), 1.7, .8, -.4)),
'Mặt trăng có mặt': lambda: nvLa('trang', -3, *[(gloc(f, 1.6), i * .3, .16, (-1) ** i * .5) for i, f in enumerate([1568, 2093, 2637, 2093, 3136])], v=2.2),
'Ốc biết phép': lambda: nvLa('oc', 8, (vut(.7, 900, 6000, 2.4, .7), 1.0, .5), *[(gloc(f, 1.2), 1.25 + i * .07, .25, (-1) ** i * .4) for i, f in enumerate([1568, 2093, 2637, 3136])]),
'Gà trống và gà mái': lambda: tron(6.2, (lay('gà3'), 0, 1.), (lay('gà mái'), 3.1, .8, .3)),
'Chim lớn kỳ lạ': lambda: vang(tron(2.6, *[(cong_huong(rang(duong(d, [(0, 150), (.3, 330), (1, 210)]), 26, .6) * (1 + .4 * np.sin(PI2 * 27 * T(d))), [(480, 5, 1), (1100, 6, .8), (2100, 8, .5)]) * hinh(int(d * SR), .06, .2), t, .55) for t, d in ((0, .6), (.75, .4), (1.25, 1.0))], *[(phatVai(i), 2.0 + i * .2, .5) for i in range(2)]), 1.3, .3),
'Ve sầu': lambda: lay('ve'),
'Vịt': lambda: tron(1.9, *[(vit(i, .20 - .01 * i), t, g) for i, (t, g) in enumerate([(0, 1), (.28, .95), (.53, .9), (.76, .8), (1.3, 1.)])]),
'Mèo đen': lambda: tron(2.8, (lay('mèo', f=tim.P('mèo')['f'] * .88, d=tim.P('mèo')['d'] * 1.1), 0, 1.), (lay('mèo', f=tim.P('mèo')['f'] * .8, d=tim.P('mèo')['d'] * .7), 1.5, .8)),
'Rùa nhỏ': lambda: tron(2.2, *[(buoc(i, 'dat'), i * .42, .5) for i in range(4)], (giong(duong(.4, [(0, 330), (.4, 420), (1, 300)]), [(0, 'm'), (.4, 'ơ'), (1, 'm')], 1.5, 1.1, .03, 2) * hinh(int(.4 * SR), .06, .14) * .4, 1.6, .9)),
'Vẹt': lambda: tron(2.6, (loc(N.loi('vet', 6), 700, 5200) * 5 * (1 + .35 * np.sin(PI2 * 60 * T(len(N.loi('vet', 6)) / SR)[:len(N.loi('vet', 6))])), 0, 1.), (qua(3, .22), 1.75, .7), (qua(5, .26), 2.1, .7)),
'Thỏ': lambda: tron(1.9, *[(trongDa(130, .16, .5), i * .24, .7, (-1) ** i * .2) for i in range(4)], *[(lachTach(i) * 1.3, 1.1 + i * .065, .8) for i in range(10)], (song(duong(.09, [(0, 1700), (1, 2300)]), (1, .2)) * hinh(4320, .01, .03), .98, .3)),
'Đom đóm': lambda: vang(tron(2.6, *[(gloc(f, 1.2), t, .32, p) for f, t, p in ((2637, 0, -.5), (3136, .35, .5), (2349, .8, 0), (3520, 1.2, .6), (2794, 1.55, -.6))], (N.deMen(.4), .3, .25), (N.deMen(.4), 1.3, .25)), 1.8, .45),
'Trâu và nghé': lambda: lay('trâu'),
'Quạ': lambda: lay('quạ'),
'Tảng đá biết nói': lambda: nvLa('da', -8, (loc(nhieu(2.4, 3, 'nau'), 40, 260) * 2 * duong(2.4, [(0, 0), (.2, 1), (1, 0)]), 0, .4), (cotket(3, .7, 30, 70), 0, .4)),
'Cây đa có mặt': lambda: nvLa('cay', -6, (cotket(6, 1.2, 40, 110), 0, .4), (loc(nhieu(3., 5), 1500, 7000) * duong(3., [(0, 0), (.4, 1), (1, 0)]), 0, .15)),
'Sói': lambda: vang(soi(), 2.2, .35),
'Cáo': lambda: lay('cáo'),
'Ong': lambda: ong(),
}
def nguoiNhom(ks, n, d, cao=0, g=.5, sd=0, tong=12, t1=.35): r = R(sd); return [(N.loi(f'{ks}{i % tong:02d}', cao + int(r.integers(-2, 4))) * 2.6, r.uniform(0, t1), g * r.uniform(.6, 1), r.uniform(-.9, .9)) for i in range(n)]
def voTay(d, n=26, sd=0):
    r = R(sd); y = trong(d)
    for i in range(n):
        f = r.uniform(900, 1800); b = r.uniform(.17, .25); t = r.uniform(0, .25)
        while t < d - .1: dat(y, loc(r.standard_normal(1400), f * .6, f * 2.4) * np.exp(-np.arange(1400) / 260), t, .5 * r.uniform(.6, 1), r.uniform(-.9, .9) if False else (i / n * 1.8 - .9)); t += b * r.uniform(.92, 1.08)
    return y * np.interp(T(d), [0, .3, d * .7, d], [.3, 1, 1, 0])
def dien(f, d, L=(1, .5, .33, .25, .2, .16)): return song(f, L, d)
CHUNG = {
'bật nảy': lambda: tron(.8, (loxo(.7, 160, 10), 0, 1.)),
'vù bay qua': lambda: (lambda x: np.vstack([x * np.cos(np.linspace(.15, 1.42, len(x))), x * np.sin(np.linspace(.15, 1.42, len(x)))]))(vut(.8, 350, 2800, 1.3, .5) * 1.3 + vut(.8, 700, 1800, 2.2, .55) * .6),
'rơi bịch': lambda: tron(1.1, (song(duong(.42, [(0, 1100), (1, 320)]), (1, .15)) * hinh(int(.42 * SR), .02, .02), 0, .28), (tram(.6, 62, 1.2), .43, 1.1), (loc(nhieu(.3, 2), 150, 1800) * tat(.3, .16, .001) * 2.6, .43, .8)),
'ngã lộn nhào': lambda: tron(2., *[(moc(R(i).uniform(120, 330), .3, [(1, 1, .12), (2.2, .7, .07), (4.4, .4, .04)], i, 1.), t, .9 * R(i + 9).uniform(.6, 1), (-1) ** i * .4) for i, t in enumerate([0, .17, .30, .47, .60, .78, .92, 1.12])], (tram(.5, 70), 1.3, 1.), (moc(1300, .6, [(1, 1, .45), (1.5, .7, .3), (2.6, .5, .2)], 4, .4), 1.42, .4)),
'ngáp': lambda: lay('ngáp'),
'ngáy': lambda: lay('ngáy'),
'cười đám đông': lambda: lay('cười'),
'ồ ngạc nhiên': lambda: vang(tron(1.9, *nguoiNhom('o', 12, 1.5, 2, .5, 7, 12, .14), *[(N.loi(f'woa{i}', c) * 2.6, .02 + i * .03, .6, (-1) ** i * .6) for i, c in enumerate((3, 5, 7, 2, 6, 8))]), .6, .12),
'vỗ tay': lambda: lay('vỗ tay'),
'khóc thút thít': lambda: lay('khóc3'),
'bước chân gỗ': lambda: lay('bước gỗ'),
'bước chân đất': lambda: lay('bước đất'),
'mở cửa': lambda: lay('cửa3', chot=.35),
'đóng sầm cửa': lambda: vang(tron(1.0, (tram(.6, 75, 1.2), 0, 1.), (loc(nhieu(.35, 3), 200, 5000) * tat(.35, .13, .0008) * 3, 0, 1.), (moc(420, .3, [(1, 1, .12), (2.4, .8, .06), (4.9, .5, .03)], 1, 1.), .015, .8), (cachRung(3), .08, .35)), .7, .2),
'gõ cửa': lambda: lay('gõ'),
'chuông cửa': lambda: vang(tron(2.0, (chuong(784, 1.4), 0, .8), (chuong(622, 1.6), .42, .8)), .8, .15),
'điện thoại reo': lambda: tron(2.6, (reo(.9), 0, 1.), (reo(.9), 1.3, 1.)),
'trống trường': lambda: vang(tron(3.2, *[(trongDa(92, .9, .7, 1.5, i), t, g) for i, (t, g) in enumerate([(0, 1), (.62, 1), (1.24, 1), (1.62, .7), (1.86, .75), (2.06, .8), (2.24, .9), (2.40, 1.)])]), 1.2, .2),
'còi xe máy': lambda: tron(.9, (coi(.18, 410), 0, 1.), (coi(.42, 410), .28, 1.)),
'xe máy nổ máy': lambda: lay('xe máy'),
'xe buýt': lambda: tron(4.0, (lay('xe buýt'), 0, 1.), (hoiPhanh(2), 3.0, .25)),
'bát đĩa va nhau': lambda: tron(1.6, *[(moc(R(i).uniform(1500, 3000), .6, [(1, 1, .3), (1.53, .8, .25), (2.4, .6, .18), (3.7, .4, .1)], i, .5), t, .7 * R(i + 5).uniform(.5, 1), R(i).uniform(-.5, .5)) for i, t in enumerate([0, .13, .22, .48, .62, .70, .98])]),
'xèo xèo nấu ăn': lambda: lay('xèo'),
'giấy sột soạt': lambda: lay('giấy'),
'viết bút chì': lambda: tron(2.6, (viet(3), 0, 1.), (viet(6), 1.25, 1.)),
'đồng xu rơi': lambda: lay('xu'),
'nhấn mạnh hài': lambda: tron(1.5, (trongDa(150, .3, .5), 0, .9), (trongDa(105, .35, .5), .17, 1.), (loc(nhieu(1.1, 4), 4000, 14000) * tat(1.1, .9, .001) * 2, .40, .7), (snare(.2, 2), .40, .5)),
'trống hồi hộp': lambda: lay('trống cuộn'),
'ting ý tưởng': lambda: vang(tron(1.6, (gloc(2093, 1.3), .06, .8), (gloc(1568, .4), 0, .4)), 1., .25),
'sai rồi': lambda: lay('sai'),
'lấp lánh': lambda: vang(tron(2., *[(gloc(f, 1.), i * .055, .34, (i % 5 - 2) * .35) for i, f in enumerate([2093, 2637, 3136, 2349, 2794, 3520, 3136, 3951, 3520, 4186])]), 1.6, .4),
'tim đập': lambda: lay('tim'),
}
