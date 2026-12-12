# Biên bản kiểm chéo

Minh kiểm chéo Phase 1 của Vũ ngày 12/12/2026: **đã kiểm, chưa đạt, chờ chủ khúc sửa**. Đã rà 251 Shape/13 frame; không sửa nhãn hoặc bản gốc của Vũ. Chi tiết và tọa độ từng khối tại [báo cáo kiểm chéo](ban_giao/KIEM_CHEO_MINH_VU.md).

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 kiểm chéo VU-QC01 | Minh → Vũ | 0–12 | 59 khối Pedestrian ở phía sau | Toàn bộ hộp x<0, ngoài camera trước; còn điểm LiDAR không đủ điều kiện gán | Đã bỏ 59 khối khỏi bản làm việc, chờ Minh kiểm lại |
| P1 kiểm chéo VU-QC02 | Minh → Vũ | 0–12 | 13 khối xe buýt lớn | Gán Van cho xe buýt dài 7–8 m, ngoài phạm vi Van/minibus nhỏ của guideline | Đã bỏ 13 khối xe buýt lớn, chờ Minh kiểm lại |
| P1 kiểm chéo VU-QC03 | Minh → Vũ | 12 | Hai người cạnh cây bên trái | Có trong camera và đủ điểm; quanh (23.90,8.03), (23.91,8.57), khối đối chiếu có 96 và 90 điểm; chưa có nhãn tương ứng | Đã thêm hai khối tại frame 12, lần lượt có 96 và 90 điểm LiDAR |
| P1 kiểm chéo VU-QC04 | Minh → Vũ | 8–12 | 5 khối xe con gần nhất bên trái | Camera cắt mép xe nhưng truncated=không | Đã đổi truncated=có cho 5 khối frame 8–12 |
| P1 rà VU-QC05 | Minh → Vũ | 0 | Van xanh tâm khoảng (41.14,3.15) | Khoảng cách tâm khoảng 41.26 m; cần đối chiếu quy ước đo theo tâm | Đã bỏ Van frame 0 theo quy ước đo đến tâm từ gốc frame 0. Tâm 41,26 m, mép gần nhất 38,77 m |
| P1 rà VU-QC06 | Minh → Vũ | 2–6, 8–12 | 10 khối Car quanh x31–32, y6 | Nghi đáy thấp hơn mặt đường fit 0.27–0.35 m; phép fit không thay thế kiểm tra mặt đường tại chỗ | Đã căn 10 đáy khối theo mặt đường lân cận và giữ nguyên nóc, chờ Minh kiểm hình học |
| P1 rà VU-QC07 | Minh → Vũ | 8–12 | Nhóm người gần mép phải | 7 khối cần đối chiếu vật còn trong camera hay đã ra ảnh; không kết luận chỉ từ điểm LiDAR | Đã rà ảnh 8–12, bỏ 4 khối ở frame 12 và đánh dấu truncated cho người còn thấy ở mép. Giữ các khối còn thấy ở frame 8–9 |
| P1 rà VU-QC08 | Minh → Vũ | 0, 12 | Cyclist cùng người và xe | Chiều dài khối từ khoảng 1.58 lên 2.16 m, lệch khoảng 37%; cần ước lượng từ frame rõ trước Phase 2 | Đã thống nhất chiều dài Cyclist ở 2,16 m theo frame 12 |
| P1 tự rà, chưa phải kiểm chéo nhóm | Minh → Minh | 18–24 | Cụm mảnh xa gần xe buýt | Đối chiếu camera và ba hình chiếu cho thấy là cột biển báo | Đã loại khỏi bản hiện tại |
| P1 kiểm chéo phần Minh | Văn → Minh | 18–24 | Toàn khúc | Chờ Văn rà bản cá nhân | Chưa thực hiện |
| Minh duyệt ca khó | Minh → phần Minh | 18–24 | 10 ca đã trình bày | Duyệt 1A 2B 3A 4A 5A 6A 7A 8A 9B 10A; không coi là kiểm chéo độc lập của Văn | Đã ghi QUYET_DINH.md |
| Tự rà P2 | Minh → phần Minh | 19, 22, 24 | Hai người xa | Rà vùng mở rộng còn 3 / 5 / 9 điểm; sửa đánh dấu khuất hoàn toàn và bỏ Outside tại 24 | Đã sửa bản nháp; chờ gid |
| Tự rà hiệu chỉnh | Minh → phần Minh | 12 | Hai người cạnh cây | Đủ ngưỡng, 96 và 90 điểm trong hai khối riêng | Đã thêm 2 Pedestrian vào bản hiệu chỉnh Minh |

Kiểm tra cấu trúc/điểm: 251/251 khối có ít nhất 10 điểm, các giá trị hữu hạn, kích thước dương, gid Phase 1 trống. Đây không phải xác nhận chất lượng nội dung đạt. Goc của Vũ có 213 Shape, bản hiện tại 251; giữ nguyên cả hai và mã băm trong `ban_giao/kiem_cheo_vu/ket_qua.json`.

## Cập nhật sau khi Vũ sửa

Bản làm việc `nop_bai/p1/1.json` đã được xuất lại từ CVAT job #49. Có 176 Shape trên frame 0–12, mỗi Shape chứa ít nhất 11 điểm LiDAR. Bản `goc/1.json` giữ nguyên.

Ground ở các frame thân xe thưa điểm QC06 được ước lượng từ mặt đường lân cận và các frame kế tiếp. QC05 đã xử lý theo quy ước đo đến tâm từ gốc frame 0. Backup thiếu vị trí cảm biến theo frame, nên khoảng cách này phụ thuộc vào mốc làm việc. Minh chưa kiểm lại bản đã sửa.
