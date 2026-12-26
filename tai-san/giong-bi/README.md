# Thư viện giọng đọc — Bi Đến Rồi

Nguồn: [Xá Lộ 2097, commit c88ba68d](https://github.com/thuexemayhanoi/xalo2097/tree/c88ba68d633520b609d64dd347e620274c74669d/tai-san/GIONG) và Voice Director của cùng chủ dự án.

- 25 hồ sơ GIONG-001–025, 441 WAV nguyên bản (250 mẫu V2), 629 tệp (tính cả bộ Voice Director), 48 kHz / PCM24 mono.
- V2 25/25 hồ sơ nguồn ghi Đạt, điểm 73–88, QA bằng máy. V3 GIONG-001 vẫn chờ QA độc lập; không tự coi là bản tốt hơn.
- WAV mẫu có lời thoại của Xá Lộ 2097; chỉ nghe tham khảo chất giọng, không ghép lời thoại cũ vào phim Bi. Dùng preset để tổng hợp lời mới, không clone người thật. Không sử dụng giọng V2 CC BY-NC, không lấy nhạc hoặc hiệu ứng.
- File nguồn Python đi kèm mẫu GIONG là tài liệu gốc; một số tham chiếu các công cụ riêng Xá Lộ, không chạy trực tiếp ở đây. Để sản xuất thoại Bi dùng công cụ độc lập `cong-cu/voice_director/vd.py`.
- Danh mục gốc Voice Director có 22 preset tiếng Việt và 9 preset Qwen đa ngữ; thông tin 25 hồ sơ Xá Lộ ở `QA-IMPORT.json`. Trong hồ sơ riêng còn có Thục Đoan, Thanh Bình, Minh Triết, giữ nguyên tên theo nguồn.
- Giữ nguyên ghi công VieNeu-TTS (Phạm Nguyễn Ngọc Bảo) Apache-2.0; xem `cong-cu/voice_director/LICENSES.md`. Không phân phối trọng số, token, mật khẩu hoặc bản ghi bên ngoài.

## Phân vai thử (chưa khóa làm phim)
Bi: Adam bựa, giọng nam trẻ tổng hợp, hậu kỳ cao độ nhẹ. Mít: Quỳnh Anh. Mẹ: Ngọc Linh. Bố: Phạm Tuyên. Ông nội: Thiền Tâm Đức. Thầy Nghiêm: Minh Đức. Bác trưởng thôn: Thái Sơn. Nghe thử trước khi chốt. Không đọc tên vai/MC vào lời thoại. Tương chưa cần giọng người.

## Kiểm tra và thử kế hoạch
```bash
python cong-cu/kiem-giong-bi.py
python cong-cu/voice_director/vd.py cast tai-san/giong-bi/test-voices.vd --cast tai-san/giong-bi/cast.proposed.json --lock /tmp/bi-voice-test.lock.json
python cong-cu/voice_director/vd.py plan tai-san/giong-bi/test-voices.vd --cast tai-san/giong-bi/cast.proposed.json --lock /tmp/bi-voice-test.lock.json
```
Cài engine offline và kiểm giấy phép theo README của Voice Director, sau đó mới thử tổng hợp câu thoại; không cam kết đã nghe thử hoặc render phim. Sau khi chủ dự án duyệt giọng, lưu voice_bible.lock.json chính thức để giữ nhân vật nhất quán.
