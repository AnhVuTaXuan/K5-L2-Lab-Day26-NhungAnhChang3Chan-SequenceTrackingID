# Báo cáo cá nhân — Đinh Hữu Minh — 2A202603129

## Thông tin và phân công

STT 3, nhóm NhungAnhChang3Chan, K5-L2. Khúc phụ trách: frame 18–24, gồm hai đầu. Nhiệm vụ: gán cuboid và tracking đoạn cuối, nhận gid từ Văn ở frame 18, tổng hợp SO_ID.csv của cả nhóm, kiểm chéo Vũ ở 0–12.

## Kết quả

- Hiệu chỉnh độc lập 11 khối ở mỗi frame 0 và 12 trong `hieu_chinh/3.json`. Hai người cạnh cây ở frame 12 có 96 và 90 điểm trong hộp.
- Phase 1 có 50 Shape trong bản gốc và 51 trong bản làm việc sau khi thêm người sát mép trái frame 18. Bản ghép nhóm có 270 Shape.
- Kiểm chéo Vũ ở 0–12, phát hiện các nhóm lỗi gồm người sau camera, bus bị gán Van, thiếu người và thiếu truncated. Đã [kiểm lại 176 Shape](../../ban_giao/kiem_cheo_vu/kiem_lai_176/README.md) và đóng VU-QC01–08.
- Phase 2 có 9 Track và một Shape đơn trong [bản xuất](../../nop_bai/p2/3.json) từ [CVAT local](http://localhost:8080/tasks/62). Khớp cả 9 vật tại frame 18. Đã cập nhật 9 mốc cuối trong [sổ 20 gid](../../SO_ID.csv). [Biên bản](../../BAN_GIAO_MINH.md) ghi kết quả ghép thử và các ca cần kiểm chéo.

## Tự đánh giá

Tâm khớp ở frame nối vẫn có thể đi kèm sai kích thước. Ví dụ gid 11 từng lệch đến 46,16% ở bản nháp. Khi dùng kích thước từ khúc trước, tôi giữ đáy hộp theo từng frame bằng cách điều chỉnh cao độ tâm. Với Mercedes, vị trí đỗ giữa hai xe giúp nối lại gid 3 sau khi van đi qua. Hai người xa còn ít điểm ở frame 19, 22 và 24 nên cần rà lại cùng Văn trước khi chốt nhóm.

## Hỗ trợ AI

Codex hỗ trợ thiết lập CVAT, phân tích ảnh và đám mây điểm, tạo và kiểm tra cuboid, Track, đối chiếu gid, cập nhật sổ ID và tài liệu. Minh duyệt 10 ca trong [bảng quyết định](../../ban_giao/duyet_10_ca_minh.json).
