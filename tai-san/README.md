# Kho tài sản "Bi Đến Rồi"

1.013 tài sản cho 200 tập, làm hoàn toàn bằng mã: 845 món hình (three.js) và 168 tiếng (numpy). Không dùng mô hình, ảnh hay âm thanh lấy từ nơi khác; nhân vật là khối tự thiết kế, không phải nhân vật Roblox.

| Nhóm | Mã | Số món | Bảng ảnh |
|---|---|---:|---|
| Nhân vật | NV001–079 | 79 | [xem](bang/NV-1.jpg) |
| Con vật, sinh vật | SV001–024 | 24 | [xem](bang/SV-1.jpg) |
| Bối cảnh | BC001–086 | 86 | [xem](bang/BC-1.jpg) |
| Đồ trong bối cảnh | DO001–199 | 199 | [1](bang/DO-1.jpg) · [2](bang/DO-2.jpg) |
| Đạo cụ riêng | DC001–230 | 230 | [1](bang/DC-1.jpg) · [2](bang/DC-2.jpg) |
| Hiệu ứng hình | HU001–047 | 47 | [xem](bang/HU-1.jpg) |
| Bộ ghép dùng chung (khung thân, biểu cảm, tóc, trang phục, phụ kiện, động tác, vật liệu, trời, đèn, máy quay, chữ) | BK001–180 | 180 | [1](bang/BK-1.jpg) · [2](bang/BK-2.jpg) |
| Âm thanh (49 nền, 47 hiệu ứng, 24 con vật, 16 nhạc, 32 tiếng động) | AT001–168 | 168 | [tệp](am/tep) |

Tên đầy đủ của từng mã: [danh-muc.json](danh-muc.json).

## QA: đạt từ 7/10

Điểm từng món nằm ở [qa.csv](qa.csv) (mở bằng Excel). Món dưới 7 đã được làm lại, nên bảng hiện không còn món nào dưới 7.

- **Hình:** máy kiểm tra dựng không lỗi, không số hỏng, ảnh không trống; sau đó Claude nhìn bảng ảnh và cho điểm. Đây là điểm chấm bằng mắt trên ảnh tĩnh nhỏ, chưa phải điểm khi vào phim.
- **Tiếng:** 5 điểm đo kỹ thuật (độ lớn, đỉnh, khoảng lặng đầu, cân hai tai, mối nối vòng) và 5 điểm do hai mô hình nhận dạng tiếng chấm xem có nghe ra đúng loại không. **Chưa có người nghe.** Nhạc bị giới hạn 8 điểm vì máy không biết giai điệu hay hay dở.

## Dùng trong phim

```sh
cd tai-san/kho && npm install          # three.js và phông chữ
node cong-cu/chup.mjs ra NV001,BC010   # chụp vài món (chạy từ gốc repo)
```

```js
import {doVat} from './kho/kho.js';                    // doVat('Đèn pin')
import {VAI} from './kho/dan-vai.js';                  // VAI['Bi']() -> {g, J}
import {DONGTAC, vaiDien} from './kho/nhan-vat.js';    // 40 động tác, ghép nhân vật mới
import {canhQuay, MAY, CHU} from './kho/canh-quay.js'; // canhQuay('Phòng khách nhà Bi'), 12 kiểu máy, 4 mẫu chữ
import {HU} from './kho/hieu-ung.js';                  // HU['Mưa'].ve(u, S), u từ 0 đến 1
const S = {g: new THREE.Group(), p: null}; scene.add(S.g);  // hiệu ứng vẽ vào S.g; làm S mới cho mỗi khung
```

Tên truyền vào là tên trong danh mục. Nhân vật cao khoảng 1,6 đơn vị, mặt nhìn về +z.

Tiếng là OGG 48 kHz stereo. Tiếng nền và phần lớn nhạc lặp vòng được (`"vong": true` trong [am/do-am.json](am/do-am.json)). Độ lớn đặt sẵn: nền −27, nhạc −18, hiệu ứng và con vật −16, tiếng động chung −15 LUFS; vài tiếng quá ngắn và gắt (bước chân, giấy, đồng xu) nhỏ hơn 2–5 dB để không vỡ.

## Làm lại

```sh
node cong-cu/chup.mjs tai-san/anh-mau DC061     # chụp lại món vừa sửa
python3 tai-san/am/cong-cu/lam-am.py AT062      # sinh lại một tiếng
python3 tai-san/am/cong-cu/nghe-thu.py AT062    # cho máy nghe lại
python3 cong-cu/qa.py --bang                    # chấm lại và dựng bảng ảnh
```

## Nguồn và nhãn AI

Tiếng người trong đám đông, nhân vật lạ và một phần tiếng chó, cười là giọng AI dựng sẵn của VieNeu-TTS (Apache-2.0), đã đổi cao độ và chồng lớp; không nhân bản giọng ai. Khi đăng video cần ghi rõ có dùng âm thanh do AI tạo. three.js: MIT. Phông Baloo 2 và Be Vietnam Pro: SIL OFL.
