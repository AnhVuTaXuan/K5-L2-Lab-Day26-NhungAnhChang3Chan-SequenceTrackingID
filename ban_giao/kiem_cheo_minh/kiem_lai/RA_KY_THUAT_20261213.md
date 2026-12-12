# Kiểm lại kỹ thuật Phase 1 đoạn Minh — 13/12/2026

Phần phân công: Văn. Thực hiện kiểm tra tự động: Codex theo yêu cầu Vũ; Vũ thông báo được Văn ủy quyền xử lý. Không thay cho xác nhận Văn đã trực tiếp quan sát CVAT.

## Kết quả

- Đã đọc lại toàn bộ 33 Shape trong `nop_bai/p1/3.json`, frames 18–24, và đếm điểm từ PCD nhị phân gốc trong `cvat/d26_nhom_backup.zip`.
- Đếm trong cuboid xoay theo yaw, không nới biên; roll/pitch của các cuboid bằng 0.
- Cả 33 Shape có từ 32 đến 14046 điểm trong hộp; khoảng cách XY tới tâm từ 20,51377 đến 31,80267 m. Đạt hai kiểm tra số học >=10 điểm và <=40 m theo quy ước tâm XY hiện dùng.
- Frame nối 18 của P1/2 và P1/3 có 6/6 Shape khớp chính xác về lớp, tọa độ/kích thước, thuộc tính, Occluded và Outside.
- Chi tiết từng Shape: [RA_KY_THUAT_20261213.csv](RA_KY_THUAT_20261213.csv).

## Giới hạn

Kết quả đếm điểm trong hộp chưa chứng minh tất cả điểm đều thuộc đối tượng. Lần rà này không xác nhận trực quan độ khít, hướng, đáy, lớp, camera visibility hay mức che khuất. Chưa đóng yêu cầu kiểm chéo trực quan nếu rubric yêu cầu bước đó.

## Hai frame Phase 2

Đếm lại gid 3/frame 7 = 9 điểm; gid 17/frame 9 = 3 điểm. Giữ nguyên annotation vì chưa có bằng chứng để chỉnh hình học. Việc ủy quyền xử lý không thay đổi ngưỡng 10 điểm trong GUIDELINE.md. Chưa nhận được quy ước cụ thể của Coach cho trường hợp nội suy còn 1–9 điểm; không ghi hai frame là đạt hoặc bị che hoàn toàn (0 điểm).
