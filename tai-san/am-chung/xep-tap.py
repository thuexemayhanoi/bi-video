"""Phân nhạc và hiệu ứng dùng chung cho từng tập trong 200 tập -> phan-am.csv.   python3 xep-tap.py <tap.txt> <phan-bo.json>
Luật xếp: nhóm chủ đề chọn nhạc mở; hiệu ứng và đạo cụ của tập chọn bản thay thế và tiếng nhấn; hai tập liền nhau không trùng bộ tiếng nhấn."""
import sys, json, csv, pathlib
G = pathlib.Path(__file__).resolve().parent
O = 60 / 88 * 4
PHAN = [('mo', 'Mở chuyện', 6), ('vd', 'Ba ví dụ hài', 6), ('bi', 'Bi yếu thế', 8), ('rac', 'Rắc rối dâng', 8), ('khung', 'Khủng hoảng', 6), ('lang', 'Lắng xuống', 4), ('nghi', 'Nghĩ ra cách', 6), ('giai', 'Giải quyết', 8), ('ket', 'Kết', 8)]
AT_FX = dict(SANG='AT002', DV='AT060', SONG='AT008', CHU='AT011', NUOC='AT015', MUA='AT014', LON='AT017', TUA='AT018', DIEN='AT019', SUONG='AT022', GIO='AT021', MO='AT071', MAU='AT025', KHOI='AT024', TRANGSAO='AT061', XU='AT030', DC='AT072', TOC='AT073', BAY='AT031', ZZZ='AT033', PHAO='AT037', MOC='AT036', LUA='AT035', LA='AT034', SET='AT074', NHO='AT065', HOA='AT083', BIEN='AT041', MAY='AT043', DUNG='AT063', DAT='AT044', VO='AT066', PHANCHIEU='AT075', NANG='AT048', BUI='AT085', BONG='AT047', TUYET='AT053', NAY='AT054', KEO='AT052', CAUV='AT051', XUYEN='AT069', NANG2='AT091', DAY='AT079', DA='AT090', CAT='AT078', BB='AT056', BAO='AT057')
DO = [('trống', 'AT154'), ('điện thoại', 'AT153'), ('chuông cửa', 'AT152'), ('xe buýt', 'AT157'), ('xe máy', 'AT156'), ('còi xe', 'AT155'), ('bút chì', 'AT161'), ('vở', 'AT160'), ('thư', 'AT160'), ('bài kiểm tra', 'AT160'), ('sổ', 'AT160'), ('sách', 'AT160'), ('lịch', 'AT160'), ('xu', 'AT162'), ('ví', 'AT162'), ('tiết kiệm', 'AT162'), ('bát', 'AT158'), ('đĩa', 'AT158'), ('mâm', 'AT158'), ('bếp', 'AT159'), ('nồi', 'AT159'), ('cửa', 'AT151'), ('tủ', 'AT149'), ('dép', 'AT147'), ('giày', 'AT147'), ('gối', 'AT142'), ('bóng đá', 'AT137'), ('cúp', 'AT145'), ('vỏ chuối', 'AT140')]
TET = ('cành đào', 'mâm cỗ Tết', 'bao lì xì', 'pháo hoa', 'bánh chưng')
def xep(t, sau):
    i, ten, _, bc, nv, vat, dc, fx = t[:8]; i = int(i); F = fx.split(','); g = (i - 1) // 25; mo = f'NC{g + 1:02d}'; q = i % 25; r = {}
    tet = any(k in dc for k in TET); ma_ = g == 7; mo_mong = {'MO', 'ZZZ'} & set(F); dua = 'TOC' in F
    r['mo'] = 'NC07' if tet and g != 6 else mo
    r['vd'] = [k for k in ('NC09', 'NC02', 'NC09', 'NC04', 'NC09', 'NC06') if k != r['mo']][i % (5 if r['mo'] in ('NC02', 'NC04', 'NC06') else 6)]
    r['bi'] = 'NC03' if mo_mong and r['mo'] != 'NC03' else 'NC05' if g in (4, 6) and i % 3 == 0 and r['mo'] != 'NC05' else 'NC10'
    r['rac'] = 'NC08' if ma_ and r['mo'] != 'NC08' and i % 2 else 'NC11'
    r['khung'] = 'NC12'; r['lang'] = 'NC03' if i % 4 == 0 and 'NC03' not in (r['mo'], r['bi']) else 'NC13'
    r['nghi'] = 'NC14'; r['giai'] = 'NC07' if tet or (g == 6 and i % 2 == 0) else 'NC06' if dua and r['mo'] != 'NC06' and r['vd'] != 'NC06' else 'NC15'
    r['ket'] = 'NC16' if i % 3 == 0 else r['mo'] + '+NC17'
    chuyen = ['CH01', 'CH02']; them = {'BAY': 'CH09', 'NANG': 'CH08', 'DAT': 'CH10', 'TOC': 'CH07', 'VO': 'CH10', 'DC': 'CH04', 'DUNG': 'CH04', 'MO': 'CH05', 'ZZZ': 'CH05', 'TRANGSAO': 'CH05', 'SUONG': 'CH05', 'CHU': 'CH06', 'TUA': 'CH06', 'NAY': 'CH09', 'LON': 'CH09', 'NHO': 'CH08', 'GIO': 'CH03', 'BIEN': 'CH03'}
    for f in F:
        if f in them and them[f] not in chuyen: chuyen.append(them[f])
    if g == 6 and 'CH06' not in chuyen: chuyen.append('CH06')
    for k in (['CH03', 'CH07', 'CH10', 'CH04', 'CH06'] * 2)[i % 5:]:
        if len(chuyen) >= 4: break
        if k not in chuyen: chuyen.append(k)
    chu = ['CH11', ('CH12', 'CH16', 'CH13', 'CH12', 'CH14')[i % 5], ('CH18', 'CH15', 'CH17')[i % 3]]
    H = ['CH19', 'CH20', 'CH21', 'CH22', 'CH23', 'CH24', 'CH25', 'CH26', 'CH27', 'CH28']; a = i % 10; hai = [H[a], H[(a + 3) % 10], H[(a + 5 + (i // 10) % 4) % 10]]; hai = list(dict.fromkeys(hai))
    cang = ['CH29', ('CH30', 'CH31')[i % 2], ('CH32', 'CH33', 'CH34')[i % 3]]; cam = [('CH35', 'CH36', 'CH39')[i % 3], ('CH37', 'CH38', 'CH40', 'CH37')[i % 4]]
    rieng = [AT_FX[f] for f in F if f in AT_FX]; dcu = []
    for m in dc.split(';'):
        for k, a_ in DO:
            if k in m.split() or k in m and ' ' in k:
                if a_ not in dcu: dcu.append(a_)
                break
    return i, ten, r, chuyen[:4], chu, hai, cang, cam, rieng, dcu[:3], sau
if __name__ == '__main__':
    L = [l.rstrip('\n').split('|') for l in open(sys.argv[1], encoding='utf8') if l.strip()]; P = json.load(open(sys.argv[2], encoding='utf8')); K = [xep(t, P[t[0]]) for t in L]
    with open(G / 'phan-am.csv', 'w', newline='', encoding='utf8') as f:
        w = csv.writer(f); w.writerow(['tap', 'ten', 'tong'] + [p[0] for p in PHAN] + ['chuyen_canh', 'chu', 'nhan_hai', 'cang_thang', 'cam_xuc', 'luat_la', 'do_vat', 'con_vat', 'nen'])
        for i, ten, r, *N, S_ in K: w.writerow([i, ten, (0, 2, -2, 1, -1)[i % 5]] + [r[p[0]] for p in PHAN] + [' '.join(x) for x in N] + [' '.join(S_['con']), ' '.join(S_['nen'])])
    nh = {tuple(k[2].values()) for k in K}; bo = {(tuple(k[2].values()), tuple(k[5]), tuple(k[3])) for k in K}; from collections import Counter
    print(len(K), 'tập;', len(nh), 'cách ráp nhạc;', len(bo), 'bộ nhạc + tiếng nhấn khác nhau'); C = Counter(m for k in K for v in k[2].values() for m in v.split('+')); print(dict(sorted(C.items()))); C = Counter(m for k in K for N in k[3:8] for m in N); print(dict(sorted(C.items()))); print('thiếu tiếng riêng:', [k[0] for k in K if not k[8]]); print('liền nhau trùng nhấn hài:', sum(K[j][5] == K[j + 1][5] for j in range(len(K) - 1)))
