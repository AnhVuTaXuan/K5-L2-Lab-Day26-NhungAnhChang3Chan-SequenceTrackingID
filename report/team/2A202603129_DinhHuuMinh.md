# Báo cáo cá nhân — Đinh Hữu Minh — 2A202603129

## Thông tin và phân công

Email: 26ai.minhdh3@vinuni.edu.vn

STT 3, nhóm NhungAnhChang3Chan, K5-L2. Khúc phụ trách: frame 18–24, gồm hai đầu. Nhiệm vụ: gán cuboid và tracking đoạn cuối, nhận gid từ Văn ở frame 18, tổng hợp SO_ID.csv của cả nhóm, kiểm chéo Vũ ở 0–12.

## Kết quả

- Hiệu chỉnh độc lập 11 khối ở mỗi frame 0 và 12 trong `hieu_chinh/3.json`. Hai người cạnh cây ở frame 12 có 96 và 90 điểm trong hộp.
- Bản gốc Phase 1 khúc Minh giữ 50 Shape; bản làm việc hiện có 33 Shape sau khi rà người sát mép trái và loại nhãn có tâm ngoài 40 m. Bản ghép nhóm có 249 Shape.
- Kiểm chéo Vũ ở 0–12, phát hiện các nhóm lỗi gồm người sau camera, bus bị gán Van, thiếu người và thiếu truncated. Đã [kiểm lại 176 Shape](../../ban_giao/kiem_cheo_vu/kiem_lai_176/README.md) và đóng VU-QC01–08.
- Bản làm việc Phase 2 hiện có 6 Track và 1 Shape đơn trong [bản xuất](../../nop_bai/p2/3.json). Frame 18 khớp 7/7 vật với khúc giữa; [sổ ID nhóm](../../SO_ID.csv) có 17 gid sau lọc phạm vi. Bản bàn giao ban đầu tại a10c21e có 9 Track và 1 Shape; số liệu đó là lịch sử, không phải bản hiện hành.

## Tự đánh giá

Tâm khớp ở frame nối vẫn có thể đi kèm sai kích thước. Ví dụ gid 11 từng lệch đến 46,16% ở bản nháp. Khi dùng kích thước từ khúc trước, tôi giữ đáy hộp theo từng frame bằng cách điều chỉnh cao độ tâm. Với Mercedes, vị trí đỗ giữa hai xe giúp nối lại gid 3 sau khi van đi qua. Hai người gid 19/20 vượt giới hạn 40 m và đã bị loại khỏi P2 làm việc; 15 cuboid tương ứng đã bị loại khỏi các bản Phase 1 làm việc; các tệp goc/ giữ nguyên.

## Hỗ trợ AI

Codex hỗ trợ thiết lập CVAT, phân tích ảnh và đám mây điểm, tạo và kiểm tra cuboid, Track, đối chiếu gid, cập nhật sổ ID và tài liệu. Minh duyệt 10 ca trong [bảng quyết định](../../ban_giao/duyet_10_ca_minh.json).

## Cập nhật rà nối sau bàn giao

Bản xuất Minh tại a10c21e ban đầu có 9 Track và 1 Shape; bản gốc được giữ trong nop_bai/p2/goc/3.json. Sau rà camera và LiDAR, bản làm việc được nối gid 3 qua frames 16–20; frame 18 hiện khớp 7/7 vật trong phạm vi 40 m với khúc giữa. Bản ghép local sau rà có 17 Track, 256 Track-frame đang hoạt động và 0 sai khác ở biên. Các nhãn có tâm ngoài 40 m đã bị loại khỏi P1/P2 làm việc và SO_ID; goc/ giữ nguyên. Xem ban_giao/kiem_cheo_minh/kiem_lai/README.md.
