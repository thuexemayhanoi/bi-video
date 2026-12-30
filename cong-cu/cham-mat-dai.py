"""Điểm chấm bằng mắt cho kho phim dài (thang 10, đạt từ 7). Bốn ý: nhận ra ngay đúng món, khối sạch không hở hay đè, màu và vật liệu, đúng phong cách khối.
Món không nêu riêng thì theo điểm chung của nhóm; món nêu riêng là món nổi hơn hoặc kém hơn mức chung khi soi bảng ảnh."""
def bo(s):
    o = set()
    for p in s.split():
        a, _, b = p.partition('-'); o |= set(range(int(a), int(b or a) + 1))
    return o
MAT = {  # nhóm: (điểm chung, {điểm: 'các số'})
 'NV': (8, {9: '80 82-84 86 87 92 93 96-100 102 104 107 111 112 114 118 119 121 122 125 126 128 130 133 135 138 141-149 152 153 155 158 162 164 167 169 170 172 175 180 184-186 189 192-196 201-206 208-211 214 219-222 225 227 229-231 233 234 236 237 243-246 248 250 251 255-258 261 264 266 269 270 272-276 278-282 285-287 289 290 292 293 298 300 302-304 306 307 309-311',
             7.5: '88 90 109 110 132 137 154 161 171 178 182 200 216 228 253 259 299', 7: '240 262 265 267'}),
 'SV': (8, {9: '25 27 30 33 34 35 37 38 41 46 49 50 52 58 59 62 63 65 66 68', 7.5: '28 36 39 44 45 48 53 57 61 69'}),
 'TP': (8, {9: '1-5 8 10 13 15 17 19 20 22 24 26-28 30 33-38 40-43 45 47 48 53 54 57', 7.5: '12 16 29 39 49 56'}),
}
def diem(ma):
    n, i = ma[:2], int(ma[2:]); c, R = MAT[n]
    for d, s in R.items():
        if i in bo(s): return float(d)
    return float(c)
