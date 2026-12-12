# Minh kiểm lại bản 176 Shape của Vũ

**Bản đã rà:** commit `4f5c3ad`, `nop_bai/p1/1.json`, ngày 12/12/2026. Kết luận: **đóng các mục VU-QC01–08 đã nêu, đủ chuyển sang ghép Phase 1**. Chưa xác nhận toàn bộ bài nhóm đạt hoặc tracking đúng vì còn thiếu bài Văn/bản ghép/gid.

| Mã | Kết quả kiểm lại | Kết luận |
|---|---|---|
| VU-QC01 | Không còn khối nằm hoàn toàn ở phía sau x<0; 59 khối của danh sách cũ đã được loại | Đóng |
| VU-QC02 | Không còn Van dài 7–8 m tương ứng xe buýt; đủ 13 khối xe buýt đã được loại | Đóng |
| VU-QC03 | F12 có hai Pedestrian tại (23.90,8.03), (23.91,8.57), đếm lại được 96 và 90 điểm bên trong. Đối chiếu camera và hình chiếu của hai cụm điểm | Đóng |
| VU-QC04 | Đủ 5 khối Car gần nhất bên trái tại F8–12 có truncated=có, đối chiếu ảnh bị cắt mép | Đóng |
| VU-QC05 | Van F0 tâm cũ (41.1413,3.1504) đã bị loại; tâm cách gốc frame 0 khoảng 41.26 m, phù hợp cách đo Vũ ghi trong QUYET_DINH.md | Đóng theo mốc đã ghi; backup thiếu vị trí cảm biến theo frame |
| VU-QC06 | Đúng 10 đáy Car F2–6,8–12 được nâng 0.078–0.179 m; nóc giữ nguyên trong sai số 0.00001 m. Soi điểm thấp lân cận ở F2/F6/F12: đáy mới gần các điểm mặt đường hơn đáy cũ; chiều cao giảm tương ứng | Đóng nghi vấn ban đầu trong giới hạn dữ liệu thưa; vẫn rà frame nối khi ghép |
| VU-QC07 | Trong nhóm bị nêu ở F8–12, còn ba hộp: F8 y≈-6.74 (truncated=có), F8 y≈-6.04 và F9 y≈-6.03 (truncated=có). Bốn hộp F12 đã loại; người còn lại gần mép phải ở F12 cũng có truncated=có. So lại camera F8/F9/F12 phù hợp thay đổi này | Đóng danh sách kiểm đã nêu; chưa khẳng định toàn cảnh đủ vật |
| VU-QC08 | 13 Cyclist F0–12 cùng chiều dài 2.158185756 m, đối chiếu chuỗi ảnh người và xe di chuyển cùng nhau | Đóng yêu cầu thống nhất chiều dài; Phase 2 vẫn cần giữ cả ba kích thước ổn định |

## Kiểm tra toàn bộ tệp

- 176 cuboid, đủ frame 0–12, không có Track, gid trống.
- 16 giá trị points hữu hạn/khối, kích thước dương, các giá trị thuộc tính hợp lệ.
- Đếm lại đủ ba góc Euler XYZ: mọi khối đều có ít nhất 11 điểm LiDAR bên trong.
- Số khối F0–12: 13,14,14,16,14,15,15,13,14,12,12,12,12.
- Bản goc/1.json giữ nguyên 213 Shape và mã băm của đợt trước. Minh không sửa nhãn của Vũ.
- Số lượng khớp các thay đổi công bố: 251 − 59 sau camera − 13 xe buýt − 1 van xa − 4 người ngoài ảnh + 2 người thiếu = 176.

## Giới hạn và bước tiếp theo

QC05 chỉ được đóng theo quy ước khoảng cách tới tâm từ gốc frame 0 đã ghi rõ; không suy rộng đó là khoảng cách thật đến xe ghi hình ở mọi frame. QC06 dùng các điểm thấp lân cận và các mẫu hình chiếu vì điểm đường dưới xe thưa; không chứng minh mặt đất chính xác tuyệt đối. Các mẫu camera mép ảnh kiểm lại là F8/F9/F12; không tự chiếu toàn bộ hộp bằng hiệu chuẩn chưa có.

Chờ Văn gửi `nop_bai/p1/2.json`, `nop_bai/p1/goc/2.json` và kiểm chéo phần Minh. Vũ ghép Phase 1, xử lý khác biệt ở 12/18 và tự kiểm trước chốt; chỉ sau đó đối chiếu bản tracking nháp với bản ghép đã sửa và nhận gid tuần tự Vũ → Văn → Minh.

Bằng chứng: [176 khối và điểm bên trong](kiem_cheo_vu/kiem_lai_176/176_cuboid.csv), [10 đáy xe trước/sau](kiem_cheo_vu/kiem_lai_176/10_day_xe_da_sua.csv), [kết quả và mã băm](kiem_cheo_vu/kiem_lai_176/ket_qua.json). Bản báo cáo kiểm chéo cũ giữ làm lịch sử, không còn là kết luận mới nhất.
