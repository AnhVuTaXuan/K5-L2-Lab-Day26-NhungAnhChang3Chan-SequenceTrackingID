# Kiểm lại phần Minh — frame 18–24

**Trạng thái:** rà kỹ thuật có hỗ trợ Codex đã cập nhật; cần Vũ duyệt và Văn xác nhận kiểm chéo trực tiếp.

## Nguồn

- Bản Phase 2 Minh: nop_bai/p2/3.json
- Bản gốc: nop_bai/p2/goc/3.json — giữ nguyên.
- Bản ghép local: nop_bai/p2/nhom.json
- Biên bản kiểm chéo chung: KIEM_CHEO.md · Hồ sơ Minh: ../README.md

## Kết quả

| Mục | Nội dung rà | Kết quả |
|---|---|---|
| P2-MINH-01 | Frame nối sau khi đồng bộ gid 3 | Frame 18 khớp 7/7 vật trong phạm vi; 0 khác biệt ở biên |
| P2-MINH-02 | Mercedes gid 3 qua đoạn van che | Nối frames 16–20 ở bản làm việc; bật Occluded 17–20; gốc giữ nguyên |
| P2-MINH-03 | Nhãn ngoài giới hạn 40 m | Đã bỏ gid 18/19/20, loại Van frame 1; gid 14 bắt đầu ở frame 2; SO_ID khớp |
| P2-MINH-04 | Ghép cả chuỗi | 17 Track, gid 1–17, 256 Track-frame đang hoạt động; SO_ID khớp; 0 khác biệt nối |
| P2-MINH-05 | Kiểm chéo độc lập của Văn và duyệt cuối | Chưa có xác nhận trực tiếp; chưa push |

15 cuboid gid 19/20 đã được loại khỏi các tệp Phase 1 làm việc; goc/ giữ nguyên.
