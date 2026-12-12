# Rà kỹ thuật hai keyframe thưa điểm trong Phase 2

**Ngày:** 12/12/2026
**Người rà:** trợ lý Codex, rà kỹ thuật có hỗ trợ công cụ
**Trạng thái:** chưa phải xác nhận kiểm chéo trực tiếp của Văn; chưa kết luận đạt tiêu chí 10 điểm.

## Phạm vi và cách rà

Đọc P2/1 và bản ghép P2, giải mã point cloud nhị phân trong `cvat/d26_nhom_backup.zip`, đếm điểm theo thể tích cuboid xoay (không nới biên), đối chiếu các Shape P1 cùng frame và xem ảnh camera frames 7–10.

| Track/frame | Tâm XYZ (m) | Kích thước L×W×H (m) | Điểm trong cuboid | Trạng thái hiện tại |
|---|---|---|---:|---|
| Car gid 3 / frame 7 | (31.65502, 6.25304, -0.98402) | 3.79252 × 1.73553 × 1.56695 | 9 | `occluded=true`, `uncertain=có`; không có thuộc tính `occlusion` |
| Pedestrian gid 17 / frame 9 | (22.08617, -9.12905, -0.77802) | 1.10981 × 0.61250 × 1.94273 | 3 | `occluded=true`, `uncertain=có`; không có thuộc tính `occlusion` |

## Nhận xét

- Đếm lại từ PCD xác nhận đúng 9 và 3 điểm. Không có bằng chứng trong lần rà này để nới hoặc dịch cuboid mà vẫn giữ khít đối tượng.
- Tính liên tục theo không gian được hỗ trợ bởi các frame lân cận: P1 có Car ở vị trí gid 3 trong frames 6 và 8–10; P1 có Pedestrian đi theo quỹ đạo gid 17 trong frames 5–8 và 10–11. Ở frame thiếu, P2 giữ nội suy trong cùng Track/gid.
- Ảnh camera gốc không có lớp phủ cuboid hay ma trận hiệu chuẩn đi kèm backup. Vì vậy không thể gắn chắc từng vùng ảnh với đúng hộp LiDAR để xác nhận trực quan mức che khuất.
- Hai frame đều dưới ngưỡng 10 điểm nếu xem như nhãn quan sát tại frame đó. Cờ `Occluded`/`uncertain` không tự làm chúng đạt ngưỡng. Lượt rà này không đủ căn cứ để đổi hình học, xóa frame hoặc tự xác nhận cách xử lý là đạt.

## Kết luận và việc còn lại

Kết luận kỹ thuật: **giữ nguyên tạm thời để bảo toàn Track, nhưng đánh dấu hai frame này là chưa được nghiệm thu theo ngưỡng điểm**. Chưa sửa annotation. Cần người có quyền chốt quy ước xem trực quan trên CVAT/đối chiếu Coach; nếu chấp nhận ngoại lệ phải có quyết định thật của người đó. Văn chưa được ghi là đã xác nhận.

Nguồn: `nop_bai/p2/1.json`, `nop_bai/p2/nhom.json`, point cloud và ảnh camera frames 7–10 trong `cvat/d26_nhom_backup.zip`.

## Cập nhật 13/12/2026 (thay trạng thái cờ nêu trên)

Đã đếm lại đúng 9/3 điểm và tắt Occluded trong P2/1 và bản ghép vì chưa có căn cứ che hoàn toàn. Giữ uncertain=có, Track/gid và hình học. Đã ghép kiểm tra độc lập từ ba khúc: 0 khác biệt, các cuboid hoạt động và cờ khớp bản nhóm. Hồ sơ checksum đã cập nhật. Vẫn chưa nghiệm thu hai frame theo ngưỡng 10 điểm; cần quy ước cụ thể cho nội suy còn 1–9 điểm hoặc hiệu chuẩn camera để rà hình học.

## Quyết định chốt bản nộp của Vũ — 13/12/2026

Sau khi mở task P2 0–12 trên CVAT và xác nhận hai đối tượng có ít điểm, Vũ yêu cầu giữ nguyên Car gid 3/frame 7 (9 điểm) và Pedestrian gid 17/frame 9 (3 điểm), ghi rõ trong báo cáo và chốt bản nộp hiện tại. Giữ hình học, cùng Track/gid, uncertain=có và Occluded=false theo bản repo; không thay đổi annotation trong lần chốt này. Số điểm là kết quả đo PCD đã lưu, không phải số đếm mới trên CVAT.

Hai frame vẫn dưới ngưỡng 10 điểm; việc chốt nộp là quyết định của Vũ, không phải xác nhận Coach chấp nhận ngoại lệ hoặc xác nhận toàn bộ kiểm chéo trực quan đã hoàn thành. Các giới hạn đã công bố được giữ trong hồ sơ để đánh giá.
