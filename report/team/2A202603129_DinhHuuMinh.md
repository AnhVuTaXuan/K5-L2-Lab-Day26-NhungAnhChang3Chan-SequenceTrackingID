# Báo cáo cá nhân — Đinh Hữu Minh — 2A202603129

## Thông tin và phân công

STT 3, nhóm NhungAnhChang3Chan, K5-L2. Khúc phụ trách: frame 18–24, gồm hai đầu. Nhiệm vụ: gán cuboid và tracking đoạn cuối, nhận gid từ Văn ở frame 18, tổng hợp SO_ID.csv của cả nhóm, kiểm chéo Vũ ở 0–12.

## Kết quả hiện có

- Đã khởi động CVAT local 2.83.0 và khắc phục backend 502 do các dịch vụ phụ thuộc chưa chạy. Backup đề nhập thành công; task Phase 1 có nhãn: http://localhost:8080/tasks/56.
- Phase 1: 50 cuboid trong đoạn 18–24; số khối từng frame: 8, 7, 7, 8, 7, 7, 6. Lớp đang có: Car, Van, Pedestrian. Đã điền occlusion, truncated, uncertain; gid để trống.
- Hiệu chỉnh độc lập: 11 khối frame 0 và 11 khối frame 12 trong hieu_chinh/3.json, có thêm Cyclist. Bản này cần so với nhóm, chưa xác nhận đồng thuận hoặc đủ vật ở các ca bị che.
- Tracking: đã chuẩn bị 9 Track local, giữ lớp và kích thước ổn định. Đây là bản nháp vì chưa nhận gid hoặc bản ghép Phase 1 từ Văn/Vũ. Task: http://localhost:8080/tasks/59/jobs/58; tệp ban_giao/3_p2_nhap_chua_gid.json.
- Đã kiểm tra cú pháp JSON, kích thước dương, đủ frame 18–24, cấu trúc cuboid CVAT 16 giá trị và số điểm bên trong mỗi khối của bản Phase 1 hiện tại đạt ít nhất 10. Kiểm tra điểm không chứng minh đã đủ mọi vật trong cảnh.
- Tự rà hình học đã loại một cột biển báo bị nhầm là người. Chưa có kiểm chéo độc lập từ Văn.

## Bằng chứng và công việc còn chờ

- nop_bai/p1/3.json: bản hiện tại.
- nop_bai/p1/goc/3.json: bản xuất cá nhân đầu tiên hợp lệ từ CVAT trước kiểm chéo nhóm, đã xuất lại từ CVAT và giữ nguyên từ đây.
- hieu_chinh/3.json: hiệu chỉnh độc lập 0 và 12, task http://localhost:8080/tasks/60.
- ban_giao/DOI_CHIEU_GID_MINH.csv: danh sách vật local cần ánh xạ gid.
- BAN_GIAO_MINH.md: các ca khó, vị trí bản tracking nháp và dữ liệu còn thiếu.
- ban_giao/KIEM_CHEO_MINH_VU.md lưu đợt trước sửa; ban_giao/KIEM_LAI_VU_176.md và ban_giao/kiem_cheo_vu/kiem_lai_176/ lưu kết quả mới nhất và mã băm bản 176 Shape.
- Đã kiểm chéo Phase 1 của Vũ tại khúc 0–12: 251 Shape, đủ 13 frame; phát hiện 59 khối sau camera, 13 khối xe buýt gán Van, 5 khối thiếu truncated và thiếu hai người ở frame 12. Đã ghi biên bản và kiểm lại bản sửa 176 Shape tại 4f5c3ad, đóng VU-QC01–08 theo phạm vi/giới hạn của báo cáo kiểm lại. SO_ID.csv chờ dữ liệu gid thực tế; chưa có JSON Phase 2 cuối cùng.
- Bàn giao lên repo gồm Phase 1 cá nhân, hiệu chỉnh, quyết định và tracking nháp; bài nhóm chưa đủ điều kiện tự kiểm cuối và chưa nộp LMS.

## Ghi chú kỹ thuật

Point cloud đã được chuyển hệ tọa độ; cần đối chiếu camera và mặt đường riêng từng frame, không dùng một cao độ đáy cố định cho cả đoạn. Vật bị che vẫn giữ kích thước thật; các frame dưới ngưỡng điểm của người ở xa cần nhóm thống nhất cách đánh dấu trong Track. Minh đã duyệt 10 ca theo 1A, 2B, 3A, 4A, 5A, 6A, 7A, 8A, 9B, 10A; quyết định này chưa thay thế bàn giao gid hoặc đồng thuận chung. Hai người cạnh cây ở frame 12 đã được bổ sung sau kiểm tra 96 và 90 điểm. Các đoạn thưa điểm được giữ trong Track nháp với uncertain, không ghi thành khuất hoàn toàn; đã bỏ Outside sai ở 24.

## Hỗ trợ AI

Theo xác nhận cho phép của Minh trong cuộc trao đổi, Codex hỗ trợ thiết lập CVAT, phân tích ảnh/point cloud, tạo và kiểm tra cuboid/Track nháp, công cụ và tài liệu. Các nhãn này không được mô tả là Minh tự gán tay; Minh cần rà soát và giải thích được kết quả trước khi nộp.
