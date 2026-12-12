# Biên bản kiểm chéo

Kết quả mới nhất: Minh đã kiểm lại bản **176 Shape tại commit 4f5c3ad**, đóng VU-QC01–08 trong phạm vi đã nêu, đủ chuyển sang ghép Phase 1. Chưa xác nhận bài nhóm đạt. Xem [báo cáo kiểm lại](ban_giao/KIEM_LAI_VU_176.md). Báo cáo 251 Shape trước sửa được giữ làm lịch sử.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 kiểm chéo VU-QC01 | Minh → Vũ | 0–12 | 59 khối Pedestrian ở phía sau | Toàn bộ hộp x<0, ngoài camera trước; còn điểm LiDAR không đủ điều kiện gán | Đã kiểm lại 4f5c3ad: đóng |
| P1 kiểm chéo VU-QC02 | Minh → Vũ | 0–12 | 13 khối xe buýt lớn | Gán Van cho xe buýt dài 7–8 m, ngoài phạm vi Van/minibus nhỏ của guideline | Đã kiểm lại 4f5c3ad: đóng |
| P1 kiểm chéo VU-QC03 | Minh → Vũ | 12 | Hai người cạnh cây bên trái | Có trong camera và đủ điểm; quanh (23.90,8.03), (23.91,8.57), khối đối chiếu có 96 và 90 điểm; chưa có nhãn tương ứng | Đã kiểm lại 4f5c3ad: đóng |
| P1 kiểm chéo VU-QC04 | Minh → Vũ | 8–12 | 5 khối xe con gần nhất bên trái | Camera cắt mép xe nhưng truncated=không | Đã kiểm lại 4f5c3ad: đóng |
| P1 rà VU-QC05 | Minh → Vũ | 0 | Van xanh tâm khoảng (41.14,3.15) | Khoảng cách tâm khoảng 41.26 m; cần đối chiếu quy ước đo theo tâm | Đã kiểm lại 4f5c3ad: đóng theo mốc gốc frame 0 đã ghi |
| P1 rà VU-QC06 | Minh → Vũ | 2–6, 8–12 | 10 khối Car quanh x31–32, y6 | Nghi đáy thấp hơn mặt đường fit 0.27–0.35 m; phép fit không thay thế kiểm tra mặt đường tại chỗ | Đã kiểm lại 4f5c3ad: đóng; dữ liệu mặt đường thưa, xem giới hạn báo cáo |
| P1 rà VU-QC07 | Minh → Vũ | 8–12 | Nhóm người gần mép phải | 7 khối cần đối chiếu vật còn trong camera hay đã ra ảnh; không kết luận chỉ từ điểm LiDAR | Đã kiểm lại 4f5c3ad: đóng |
| P1 rà VU-QC08 | Minh → Vũ | 0, 12 | Cyclist cùng người và xe | Chiều dài khối từ khoảng 1.58 lên 2.16 m, lệch khoảng 37%; cần ước lượng từ frame rõ trước Phase 2 | Đã kiểm lại 4f5c3ad: đóng |
| P1 tự rà, chưa phải kiểm chéo nhóm | Minh → Minh | 18–24 | Cụm mảnh xa gần xe buýt | Đối chiếu camera và ba hình chiếu cho thấy là cột biển báo | Đã loại khỏi bản hiện tại |
| P1 kiểm chéo phần Minh | Văn → Minh | 18–24 | Toàn khúc | Chờ Văn rà bản cá nhân | Chưa thực hiện |
| Minh duyệt ca khó | Minh → phần Minh | 18–24 | 10 ca đã trình bày | Duyệt 1A 2B 3A 4A 5A 6A 7A 8A 9B 10A; không coi là kiểm chéo độc lập của Văn | Đã ghi QUYET_DINH.md |
| Tự rà P2 | Minh → phần Minh | 19, 22, 24 | Hai người xa | Rà vùng mở rộng còn 3 / 5 / 9 điểm; sửa đánh dấu khuất hoàn toàn và bỏ Outside tại 24 | Đã sửa bản nháp; chờ gid |
| Tự rà hiệu chỉnh | Minh → phần Minh | 12 | Hai người cạnh cây | Đủ ngưỡng, 96 và 90 điểm trong hai khối riêng | Đã thêm 2 Pedestrian vào bản hiệu chỉnh Minh |

Kết quả lịch sử trước sửa — kiểm tra cấu trúc/điểm: 251/251 khối có ít nhất 10 điểm, các giá trị hữu hạn, kích thước dương, gid Phase 1 trống. Đây không phải xác nhận chất lượng nội dung đạt. Goc của Vũ có 213 Shape, bản hiện tại 251; giữ nguyên cả hai và mã băm trong `ban_giao/kiem_cheo_vu/ket_qua.json`.

## Cập nhật sau khi Vũ sửa

Bản làm việc `nop_bai/p1/1.json` đã được xuất lại từ CVAT job #49. Có 176 Shape trên frame 0–12, mỗi Shape chứa ít nhất 11 điểm LiDAR. Bản `goc/1.json` giữ nguyên.

Ground ở các frame thân xe thưa điểm QC06 được ước lượng từ mặt đường lân cận và các frame kế tiếp. QC05 đã xử lý theo quy ước đo đến tâm từ gốc frame 0. Backup thiếu vị trí cảm biến theo frame, nên khoảng cách này phụ thuộc vào mốc làm việc. Minh đã kiểm lại bản sửa: 176/176 khối có ít nhất 11 điểm, các mục VU-QC01–08 đã đóng theo phạm vi và giới hạn ghi trong ban_giao/KIEM_LAI_VU_176.md. Chờ bài Văn và kiểm nối để ghép nhóm.

## Bổ sung khúc 12–18

Tự kiểm 63 Shape do Vũ bàn giao với hỗ trợ AI, đủ frame 12–18. Mỗi Shape chứa ít nhất 11 điểm LiDAR. Hai frame gối lấy từ các tệp Phase 1 của Vũ và Minh. Kết quả so khớp ở hai mốc chỉ kiểm tra tính nhất quán của file ghép.

Rà lại các ca khó ở frame 17 gồm một xe đỗ xa và hai người phía xa. Hai cụm người sát lề trái ở frame 16–17 có dưới 10 điểm trong vùng thử và được để ngoài bản ghép. Việc kiểm chéo độc lập khúc 12–18 và quy ước đo khoảng cách theo vị trí cảm biến vẫn cần xác nhận.
