# Xưởng làm phim Bi Đến Rồi

Một tập phim = một file chữ `phim/tap-XXX/kich-ban.txt`. Các bước dưới đây biến file đó thành MP4 dọc 1080×1920, 2:30–2:55, có giọng Bi, nhạc, tiếng động, chữ chạy và nhãn chữ to. Không dùng dịch vụ trả phí.

## Mỗi tập có gì trong repo

| File | Nội dung |
|---|---|
| `kich-ban.txt` | Kịch bản: lời đọc và cách dựng từng cảnh |
| `phu-de.srt` | Phụ đề khớp giọng đọc |
| `thumbnail.jpg` | Ảnh bìa 1080×1920 |
| `seo.json` | Tiêu đề, mô tả, từ khóa, hashtag, bình luận ghim, thông tin đăng |

MP4 không để trong repo vì nặng. Chủ kênh đã chọn (27/12/2026): toàn kênh không dành cho trẻ em, nên `danh_cho_tre_em` là `false`. Nhớ bật nhãn nội dung AI, vì giọng đọc là giọng AI.

## Các bước

```sh
T=/duong/dan/tam/001
python3 xuong/dich.py phim/tap-001 $T                 # kịch bản -> loi.txt, phim.json (thời gian ước lượng)
VIENEU_DIR=<thư mục vieneu_tts.py> ~/.vieneu-tts/venv/bin/python xuong/doc.py $T   # đọc bằng giọng Bi đã khóa
python3 xuong/dich.py phim/tap-001 $T                 # canh cảnh theo giọng thật, ra phu-de.srt và seo.json
node xuong/quay.mjs $T/phim.json $T/khung             # quay hình 720×1280, chạy lại là nối tiếp
python3 xuong/am.py $T                                # trộn giọng, nhạc, tiếng động, −14 LUFS
node xuong/chu.mjs $T phim/tap-001/thumbnail.jpg      # chữ chạy và ảnh bìa
python3 xuong/ghep.py $T "Tập 001.mp4"                # ghép thành phim
```

Trước khi đăng, gắn nút ĐĂNG KÝ động vào gần cuối phim:

```sh
node xuong/nut-dang-ky.mjs nut                        # vẽ nút một lần, dùng cho mọi tập
python3 xuong/gan-nut.py $T/phim.json "Tập 001.mp4" nut "Tập 001 có nút.mp4"
```

Chỉ đoạn vài giây có nút bị nén lại; công cụ tự kiểm phần hình còn lại giữ nguyên từng gói. Nó tự tránh cảnh cận mặt; muốn chọn chỗ khác thì ghi thêm số giây ở cuối lệnh. Lịch đăng và mã video YouTube của từng tập nằm trong `phim/lich-dang.csv`.

Xem thử nhanh: `node xuong/quay.mjs $T/phim.json $T/xem --mau 1 --w 360 --h 640 --N 1` rồi `python3 xuong/bang.py $T/xem bang.jpg`. Chia việc cho nhiều máy: thêm `--phan i/n`.

Giọng dùng `cong-cu/doc-giong-mc.py` và `giong-mc/` của nhánh `giong-mc-bi`.

## Cú pháp kịch bản

Đầu file là các dòng `khóa: giá trị`: `tap, ten, tieude (tối đa 100 ký tự), mota (\n là xuống dòng), tukhoa, hashtag, ghim, bia (DÒNG 1/DÒNG 2), bia_canh (số cảnh làm ảnh bìa), bia_luc (0–1), bia_nang (nâng khung bìa lên, 0,2 = một phần năm chiều cao, để chữ không che chân nhân vật)`. Không dùng dấu `|` ở phần này.

Các đoạn: `# mo, # vd, # bi, # rac, # khung, # lang, # nghi, # giai, # ket`. Nhạc đổi theo đoạn.

Mỗi cảnh một dòng, ba phần cách nhau bằng `|`:

```
QB trung! *gio | ME.nga.nn@.1^nang =Ghế_nhựa@.75,-.1,40 | Tới chiều, mẹ vừa ngồi xuống, *gãy luôn* cái ghế! !!RẮC!
```

1. **Bối cảnh và máy quay.** Mã bối cảnh (có thể thêm `:biến thể` và `~trời`), bỏ trống thì giữ bối cảnh cũ. Góc máy: `rong trung can thap cao xa nghieng`; `+` đẩy vào, `-` lùi ra, `<` `>` lướt ngang, `!` rung. Hiệu ứng phủ: `*mua *gio *la *tuyet *keo *hoa *giay *xu *phao *set *bui *sao *lapl *bong *suong *cauvong *da *rung`.
2. **Những gì có trong cảnh.** Người: `MÃ.động tác.nét mặt`; đồ vật `=Tên_đồ`; con vật `%Tên_con`; chữ khối `"CHỮ"`. Sau đó: `@x,z,xoay`, `/cao`, `*phóng to`, và các thuộc tính `^`: `to nho no bien nang roi nhay run lac xoay nghieng lo bay nam di toi sang mau=#hex song not tim hoi than bong zz khoi lua dien gio cam=Đồ_cầm doi=Đồ_đội d2=động tác sau m2=nét mặt sau`. Không ghi vị trí thì máy tự xếp.
3. **Lời đọc.** `*từ khóa*` tô đỏ trong chữ chạy, `!!CHỮ TO` là nhãn chữ bật lên, `~AT048@0.2:-3` chèn tiếng động, `+.5s` nghỉ thêm.

Danh sách mã bối cảnh, vai, động tác, nét mặt nằm ở đầu `dich.py`; tên đồ vật và con vật phải có trong `tai-san/danh-muc.json`.

## Công thức kể chuyện

Luật lạ → vài ví dụ buồn cười → chỗ dở của Bi → rắc rối → lúc nguy → chỗ dở hóa ra lại là cách giải → kết ấm hoặc bất ngờ. Khoảng 730–770 chữ, 65–80 cảnh. Không chê ngoại hình, vùng miền, bệnh tật; không có việc nguy hiểm để trẻ bắt chước.

## Ghi thêm

- `=Tấm_bảng_viết_tay@.6,0^chu=HÉT_HỘ~MIỄN_PHÍ`: ghi chữ riêng lên biển, bảng, lá thư, tờ lịch (`ngày~thứ~tháng`), bộ đếm. Dấu `~` là xuống dòng.
- `"CÔ_ƠI"@0,.1/2.0*.8`: chữ nổi. Chữ dài tự bẻ dòng, tự nâng lên trên đầu người và tự thu cho vừa khung.
- Đồ đi liền với động tác được tự thêm: `xemay` có xe máy, `dapxe` có xe đạp, `quet` có chổi (trừ khi đã `^cam=` món khác), `trong` có trống, `be` có em bé.
- `ngoi`: trong nhà tự có ghế, ngoài trời tự ngồi bệt; đặt cạnh ghế, sofa, giường, võng, thuyền… thì ngồi lên món đó. Ép bằng `^ghe` hoặc `^bet`.
- Thuyền, thúng chai, phao, cảnh bơi: sân khấu tự dời ra mặt nước.
- `may-nhanh.js`: máy quay đứng yên trong một cảnh nên nền chỉ vẽ một lần, bốn lượt lệch nhẹ cho mịn nét. Mỗi khung vẽ nhân vật trước, rồi đọc bản đồ bóng để biết ô nào của nền bị che nắng và chỉ tô lại đúng các ô đó. Khớp với bản vẽ đủ (`khung(..., true)`): vài điểm ảnh lệch quá 8/255 trên cả khung. Một khung khoảng 0,35 giây trên máy 2 nhân, bản trước 0,6 giây.
- `bia_canh`: đếm từ 1 (cảnh đầu tiên là 1).

### Biến đổi trên người

| Viết | Ra hình |
|---|---|
| `^tocK`, `^tocbayK`, `^moc` | tóc dài chấm đất, tóc bay ngược, tóc mọc dần |
| `^mayK`, `^khongmay`, `^kinh` | lông mày dựng khối, mất lông mày, đeo kính cận |
| `^coK`, `^rangK`, `^amK`, `^lanh` | bắp tay cuồn cuộn, răng phát sáng, bàn tay nóng, bàn tay đóng băng |
| `^khet`, `^bitmui`, `^hoabong`, `^hoK` | cháy khét, quàng khăn bịt mũi, hóa thành cái bóng, đứng trong hố sàn vỡ |
| `^mon=bao` | đầu hóa món ăn: `bao bun ot chanh rau kem cam cachua xucxich saurieng` |
| `^banh` | bàn chân hóa bánh xe, lướt đi thay cho bước |
| `^cai=90` | giơ ngón cái: 0 lên, 90 phải, -90 trái, 180 xuống; `^cai=90~-90` quay dần, `^cai=xoay` quay tít, `^cai=xoay~90` quay rồi dừng, `^cai=khan` quấn khăn. Con vật cũng dùng được |
| `^cay` | ăn cay: mặt đỏ gay, môi sưng (`^cay1.2` sưng to hơn) |
| `^lua` | thở ra lửa về bên phải; `^lua-1` về bên trái, `^lua.3` ngọn lửa bé màu xanh |
| `^gia`, `^tre`, `^tre.8` | hóa già (tóc bạc, kính, lưng còng), hóa em bé ngậm ti, hóa trẻ con cỡ .8 |
| `^taydai=1.3~20` | cánh tay dài thêm 1.3, hướng 20 độ (0 phải, 90 lên, 180 trái); thêm `~1` vươn rồi rụt, `~2` với hụt, `~3` dài sẵn. Dài từ 3 trở lên thì khung hình không ôm theo |
| `^cala`, `^chumbong`, `^chumbong1` | cầm chiếc lá, ngồi giỏ mây dưới chùm bóng bay, chỉ cầm chùm bóng |
| `^mui=Ổ_bánh_mì`, `^mui=mam` | thơm mùi món đồ bất kỳ trong kho, bốc mùi mắm tôm |
| `^re1`, `^re2`, `^re3` | chân mọc rễ, từ mức 2 trở lên có tán lá trên đầu; `^re=cachua`, `duahau`, `tochim`, `hoa` ra quả, có tổ chim, nở hoa |
| `^kepmui` | kẹp cái kẹp phơi đồ lên mũi |
| `^son#mã` | đổi hẳn màu; `^mau#mã` đổi màu dần |

### Hiệu ứng cả cảnh (ghi sau cỡ cảnh)

`*ngap` nước ngập sàn, `*vuc` vực sâu, `*khuya` tối, `*tat` tắt đèn, `*bung` tối rồi bừng sáng, `*chop` đèn chớp, `*hetbong` cất quả bóng trên sân, `*rap` biển rạp chiếu phim (hội trường), `*nuoc` dời sân khấu ra mặt nước (bến sông, bãi biển, ao). `NX:hoa~dem` có trời đêm ngoài vườn.

### Quay bằng máy GitHub

Ghi số tập vào `xuong/hang-doi.txt` rồi đẩy lên nhánh `lo-1` hoặc `lo-2`: mỗi tập một máy, tối đa 10 máy cùng lúc (`.github/workflows/quay-phim.yml`). Mỗi máy chạy `xuong/lam-mot.sh`: đọc giọng, quay, ghép, gắn nút đăng ký, kiểm. Phim, phụ đề, ảnh bìa và bảng kiểm nằm trong Artifacts của lượt chạy, giữ 7 ngày. Máy chỉ đọc repo.

Một tập mất 35–90 phút trên máy GitHub, còn máy 2 nhân Intel mất khoảng 17 phút. Đo ngày 27/12/2026 (`xuong/do-may.sh`, kết quả của lượt `000`): mọi khâu nhanh ngang nhau, chỉ hai lượt tô màu chậm hơn 2–11 lần. Hai lượt này đọc ảnh vân, bóng đổ và ánh sáng môi trường nhiều nhất, nên muốn nhanh hơn thì giảm số lần đọc ảnh ở đó. Phiên bản Chrome không ảnh hưởng.
