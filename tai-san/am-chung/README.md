# Âm thanh dùng chung cho 200 tập

18 bản nhạc (NC01–NC18) và 40 hiệu ứng nhỏ (CH01–CH40), tính bằng công thức, không dùng bản thu hay mẫu của ai. Dùng kèm 168 tiếng ở `../am` (mã AT).

| Tệp | Việc |
|---|---|
| `tep/` | 58 tiếng OGG 48 kHz. Nhạc −18 LUFS, hiệu ứng −16 LUFS |
| `danh-muc.json` | Tên, nhóm, dùng khi nào, độ dài, số đo |
| `phan-am.csv` | Mỗi tập một dòng: nhạc cho 9 đoạn truyện, tông, tiếng chuyển cảnh, chữ, nhấn hài, căng thẳng, cảm xúc, tiếng riêng |
| `phoi-nhac.py` | Ráp nhạc cho một tập, dài đúng số giây cần, trộn được với giọng và hiệu ứng |
| `xep-tap.py`, `nguon/` | Sinh lại `phan-am.csv` |
| `lofi.py`, `nhac18.py`, `hieu40.py`, `lam-am-chung.py` | Mã tạo ra 58 tiếng |

```sh
python3 phoi-nhac.py 133 164 nhac.wav                                              # nhạc tập 133, dài 164 giây
python3 phoi-nhac.py 32 160 phim.wav --giong giong.wav --tieng "CH01@2.9 CH12@5.5:-3"   # trộn đủ; số sau dấu : là tăng giảm dB
python3 xep-tap.py nguon/tap.txt nguon/phan-bo-am.json                              # xếp lại bảng 200 tập
```

Cần Python có numpy, scipy, soundfile và FFmpeg có rubberband.

## Cách ráp
- Mọi bản cùng 88 nhịp/phút, Sol trưởng hoặc Mi thứ, một ô nhịp dài 2,727 giây. NC01–NC15 dài 16 ô và lặp vòng không vấp; nửa đầu thưa, nửa sau đầy.
- Một tập 2:44 là 60 ô: mở 6, ba ví dụ 6, Bi yếu thế 8, rắc rối 8, khủng hoảng 6, lắng 4, nghĩ cách 6, giải quyết 8, kết 8. Phim dài ngắn khác thì công cụ tự co giãn.
- Nhạc mở theo nhóm chủ đề của tập; tập có đồ Tết dùng bản dân gian; tập ngủ, mơ dùng bản giấc mơ. Một phần ba số tập kết ấm (NC16), còn lại kết lật hài (NC17); đổi tay trong CSV nếu truyện cần khác.
- Mức trộn: giọng −15 LUFS, nhạc −27 và lùi thêm khi có lời, cả phim −14. Khoảng 2–3 hiệu ứng mỗi 10 giây, đặt đúng lúc cắt cảnh, hiện chữ hoặc có hành động.

Chất lượng mới được đo bằng máy (độ to, mối nối, loa điện thoại, máy nhận dạng tiếng), chưa có tai người duyệt.
