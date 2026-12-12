# Rà kỹ thuật và quyết định nhóm về hai frame thưa điểm

Ngày cập nhật: 13/12/2026. Rà kỹ thuật: Codex theo yêu cầu Vũ. Quyết định nhóm do Vũ chốt.

| Đối tượng | Frame | Điểm trong cuboid | Trạng thái bản nộp |
|---|---:|---:|---|
| Car gid 3 | 7 | 9 | Cùng Track/gid, uncertain=có, Occluded=false |
| Pedestrian gid 17 | 9 | 3 | Cùng Track/gid, uncertain=có, Occluded=false |

## Bằng chứng

Đếm PCD nhị phân từ cvat/d26_nhom_backup.zip trong cuboid xoay, không nới biên. P1 có Car ở frame 6 và 8–10; Pedestrian ở frame 5–8 và 10–11. Không có Shape P1 tương ứng tại hai vị trí dưới ngưỡng. Vũ đã mở CVAT và thông báo hai đối tượng rất ít điểm. Số đếm 9/3 là kết quả đo PCD đã lưu.

## Quyết định áp dụng

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.

Giữ hình học hiện tại; không nới hộp để đủ điểm, không xóa Track hoặc dùng Outside chỉ vì thiếu điểm. Cờ Occluded đã tắt tại 1c491ac do chưa có bằng chứng che hoàn toàn. Việc chờ Coach trong ghi chú cũ được thay thế bởi quyết định nhóm này.

## Kiểm tra và giới hạn

Ghép từ ba khúc có 0 khác biệt ở frame nối; bản nhóm khớp các trạng thái hoạt động và cờ. Backup thiếu ma trận hiệu chuẩn/lớp phủ camera nên kiểm tra này không xác nhận chắc mức che khuất, độ khít hoặc tất cả điểm trong hộp thuộc đối tượng. Quyết định giữ trạng thái ước lượng không phải xác nhận kiểm chéo trực quan độc lập của Văn.
