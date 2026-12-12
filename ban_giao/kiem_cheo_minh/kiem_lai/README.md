# Kiểm lại phần Minh — frame 18–24

**Trạng thái: rà kỹ thuật đã cập nhật, còn chờ xác nhận độc lập và quyết định nhóm cho các frame dưới ngưỡng.**

## Nguồn

- Bản làm việc Minh: [nop_bai/p2/3.json](../../../nop_bai/p2/3.json), SHA-256 bản đã nối theo gói Vũ: `0c0b39bc71d13cfe22526ebbd18290421d17ab90adc851675578416891741eac` (chưa được kèm trong gói; bản trên nhánh vẫn giống goc).
- Bản gốc: [nop_bai/p2/goc/3.json](../../../nop_bai/p2/goc/3.json), SHA-256: 75670fd27db5e955fde841cfd2c3728b65dda37650d4ddd53936ce34755ae88b.
- Bản Phase 2 nhóm theo hồ sơ Vũ: `nop_bai/p2/nhom.json`, SHA-256 dự kiến `122115dc19bbe5f96d06f9eef5f6afffa04a07445e7b64817a7fedde1b44c7c7`; chưa có trong gói/nhánh nhận.
- [Biên bản kiểm chéo chung](../../../KIEM_CHEO.md) · [Hồ sơ Minh](../README.md).

## Kết quả

| Mục | Nội dung rà | Kết quả |
|---|---|---|
| P2-MINH-01 | Frame 18 đủ vật và khớp khúc liền trước | Bản thử Vũ báo 10/10; nhánh nhận hiện 10/9, chờ đồng bộ bản Minh |
| P2-MINH-02 | Mercedes gid 3 qua đoạn van che | Bản thử nối frames 16–20; bản nhận chỉ cập nhật phía Văn 16–18, chưa cập nhật phía Minh; frame 16 có 29 điểm, frames 17–20 có 0 điểm trong hộp thử và bật Occluded. Bản gốc giữ nguyên |
| P2-MINH-03 | Gid 19 frame 19; gid 20 frames 22 và 24 | 3/3/8 điểm, dưới ngưỡng 10; chưa sửa và chờ quyết định nhóm |
| P2-MINH-04 | Ghép cả chuỗi, gid, SO_ID và sai khác biên | Kết quả bản thử Vũ: 20 Track, 280 lượt Track-frame, 0 sai khác; chưa phải kết quả nhánh nhận |
| P2-MINH-05 | Kiểm chéo độc lập của Văn và duyệt cuối | Chờ xác nhận độc lập và đồng bộ đủ tệp |

Rà camera hỗ trợ việc nối liên tục Mercedes khi van che khuất, nhưng không tự giải quyết các lượt gid 19/20 dưới ngưỡng. Không xem bản này là duyệt LMS cuối cho đến khi nhóm xem các mục còn chờ.
