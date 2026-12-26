# Xưởng làm phim Bi Đến Rồi

Một tập phim = một file chữ `phim/tap-XXX/kich-ban.txt`. Các bước dưới đây biến file đó thành MP4 dọc 1080×1920, 2:30–2:55, có giọng Bi, nhạc, tiếng động, chữ chạy và nhãn chữ to. Không dùng dịch vụ trả phí.

## Mỗi tập có gì trong repo

| File | Nội dung |
|---|---|
| `kich-ban.txt` | Kịch bản: lời đọc và cách dựng từng cảnh |
| `phu-de.srt` | Phụ đề khớp giọng đọc |
| `thumbnail.jpg` | Ảnh bìa 1080×1920 |
| `seo.json` | Tiêu đề, mô tả, từ khóa, hashtag, bình luận ghim, thông tin đăng |

MP4 không để trong repo vì nặng. `seo.json` để trống ô `danh_cho_tre_em`: chủ kênh tự chọn khi đăng. Nhớ bật nhãn nội dung AI, vì giọng đọc là giọng AI.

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

Xem thử nhanh: `node xuong/quay.mjs $T/phim.json $T/xem --mau 1 --w 360 --h 640 --N 1` rồi `python3 xuong/bang.py $T/xem bang.jpg`. Chia việc cho nhiều máy: thêm `--phan i/n`.

Giọng dùng `cong-cu/doc-giong-mc.py` và `giong-mc/` của nhánh `giong-mc-bi`.

## Cú pháp kịch bản

Đầu file là các dòng `khóa: giá trị`: `tap, ten, tieude (tối đa 100 ký tự), mota (\n là xuống dòng), tukhoa, hashtag, ghim, bia (DÒNG 1/DÒNG 2), bia_canh (số cảnh làm ảnh bìa), bia_luc (0–1)`. Không dùng dấu `|` ở phần này.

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
- `may-nhanh.js`: trong một cảnh máy quay đứng yên, nên nền và bóng của nền chỉ vẽ một lần; mỗi khung chỉ tô lại vùng có vật động. Ảnh khớp từng điểm ảnh với cách vẽ đủ.
