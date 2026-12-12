# Nhận bàn giao phần Minh

Bản cập nhật: xem [bàn giao Vũ và khúc 12–18](BAN_GIAO_VU_KHUC_12_18.md) và [biên bản kiểm tra nối Phase 2](KIEM_CHEO_PHASE2_12_18.md).

Chạy `git pull origin main` ở repo nhóm. Xem [mốc chốt Phase 1 và checklist chuyển Phase 2](CHOT_PHASE1.md) trước khi mở bản ghép. Các mục bàn giao ban đầu của Minh bên dưới là lịch sử trước mốc chốt.

| Sản phẩm | Tệp | Trạng thái |
|---|---|---|
| Phase 1, 50 cuboid ở 18–24 | [3.json](../nop_bai/p1/3.json) | Đã xuất từ CVAT, chờ Văn kiểm chéo |
| Bản gốc Phase 1 | [goc/3.json](../nop_bai/p1/goc/3.json) | Giữ nguyên |
| Hiệu chỉnh 0/12 | [hieu_chinh/3.json](../hieu_chinh/3.json) | Mỗi frame 11 khối, chờ nhóm đối chiếu |
| Tracking nháp 9 vật | [3_p2_nhap_chua_gid.json](3_p2_nhap_chua_gid.json) | Chưa có gid, chưa phải bài Phase 2 cuối cùng |
| Bảng vật cần nhận gid | [DOI_CHIEU_GID_MINH.csv](DOI_CHIEU_GID_MINH.csv) | Văn điền gid đúng vật và người cấp gốc |
| Minh kiểm chéo Vũ | [KIEM_LAI_VU_176.md](KIEM_LAI_VU_176.md) | Đã kiểm lại 176 Shape, đóng VU-QC01–08 trong phạm vi đã nêu |
| Báo cáo Minh | [Báo cáo cá nhân](../report/team/2A202603129_DinhHuuMinh.md) | Đã cập nhật phần thực hiện và phụ thuộc còn chờ |
| Danh mục mã băm | [danh_muc_ban_giao_minh.json](danh_muc_ban_giao_minh.json) | Để đối chiếu đúng tệp tại đợt bàn giao |

## Mở bài Minh trên CVAT của thành viên khác

JSON ở trên là annotations từ backup, không phải tệp ảnh hay định dạng tùy ý của Upload annotations. Đóng gói với backup đề rồi dùng **Tasks → Create from backup**. Chạy từ gốc repo, Python không cần thư viện ngoài. Ví dụ PowerShell:

```powershell
python -X utf8 tools/tao_backup_ca_nhan.py nop_bai/p1/3.json --goc cvat/d26_nhom_backup.zip --ra "$env:TEMP/Minh_P1_review.zip" --ten D26-P1-Minh-review
python -X utf8 tools/tao_backup_ca_nhan.py ban_giao/3_p2_nhap_chua_gid.json --goc cvat/d26_nhom_backup.zip --ra "$env:TEMP/Minh_P2_DRAFT_review.zip" --ten D26-P2-Minh-DRAFT-CHO-GID
python -X utf8 tools/tao_backup_ca_nhan.py hieu_chinh/3.json --goc cvat/d26_nhom_backup.zip --ra "$env:TEMP/Minh_calibration_review.zip" --ten D26-Minh-hieu-chinh-0-12
```

Công cụ từ chối ghi đè backup đã tồn tại; dùng tên mới nếu cần tạo lại. ZIP chứa dữ liệu đề chỉ để mở local, không commit. Các URL localhost trong báo cáo chỉ mở task trên máy Minh. Đã kiểm tra ba gói tạo ra giữ nguyên PCD/RGB, đúng JSON và không hỏng ZIP; bản nhãn trước đó đã được mở trong CVAT.

## Thứ tự chốt phần còn lại

1. Văn gửi `nop_bai/p1/2.json`, bản `goc/2.json`, kiểm chéo Minh ở 18–24 và thống nhất frame nối 18.
2. Vũ đã xử lý VU-QC01–08 và Minh đã kiểm lại, đóng trên bản 176 Shape tại 4f5c3ad; giữ goc/. Nhóm so hiệu chỉnh 0/12, đặc biệt lớp xe buýt và ngưỡng khoảng cách.
3. Vũ ghép Phase 1, xử lý khác biệt, xuất `nop_bai/p1/nhom.json` và tự kiểm. Không dùng tên commit `Phase 1` để tuyên bố cả nhóm đã đạt khi còn thiếu dữ liệu.
4. Vũ/Văn gửi sổ gid toàn nhóm, đối chiếu đúng vật ở frame 18, dải số đã dùng và người cấp đầu tiên. Không dùng CVAT object ID hoặc khóa local làm gid.
5. Minh cập nhật SO_ID.csv, đối chiếu bản Track nháp với bản ghép Phase 1 đã sửa; chốt JSON Phase 2 và lưu goc/ trước kiểm chéo. Chưa được đưa bản nháp thiếu gid vào nop_bai/p2/.
6. Ghép Phase 2, kiểm nối 12/18 và toàn chuỗi; hoàn thiện báo cáo nhóm/cá nhân, tự kiểm và nộp theo phân công. Mỗi người tự nộp link trên LMS.

Hiện không thiếu thêm thông tin cá nhân của Minh để bàn giao. Những việc còn treo cần dữ liệu hoặc sửa bài từ Vũ/Văn, không thể hoàn tất chỉ bằng bản Minh hiện có.

## Bàn giao khúc Văn phụ trách (12–18)

- [Bản Track nháp khúc 12–18](2_p2_nhap_gid.json) có 13 Track và hai vật xuất hiện theo Shape một frame.
- [Bảng gid gợi ý tại frame 12 và 18](DOI_CHIEU_GID_12_18_NHAP.csv) lấy từ kết quả ghép thử Phase 1. Các cột frame đầu và cuối lấy theo chuỗi đã ghép, người cấp là dự kiến theo khúc vật xuất hiện đầu tiên.
- Vũ và Minh đối chiếu vật và gid tại hai frame gối trước khi điền SO_ID.csv và chốt bài Phase 2. Kiểm tra kích thước Track và các ca gián đoạn trước lần xuất cuối.

### Cập nhật bàn giao khi chốt Phase 1

- [Bản ghép Phase 1](../nop_bai/p1/nhom.json) đã tự kiểm đạt, gồm 270 Shape trên 25 frame. Dùng bản này làm đầu vào cho Phase 2.
- Frame 18 có 9 vật. Vật bổ sung là người sát mép trái, dùng gid dự kiến 15 nối tiếp từ frame 17. Người phía trong vỉa hè ở frame 24 vẫn giữ Shape Minh đã gán.
- Các gid trong bảng bàn giao là gợi ý để đối chiếu với Track của Minh. Minh điền SO_ID.csv sau khi rà nhận diện và xác nhận mã.

## Bàn giao Phase 2 cho Minh

Bản Phase 2 của Vũ (frame 0–12) và khúc 12–18 do Vũ bổ sung với hỗ trợ AI đã được xuất từ CVAT. Bản làm việc nằm ở `nop_bai/p2/1.json` và `nop_bai/p2/2.json`. Các bản xuất đầu tiên nằm trong `goc/`.

- [Bảng gid đã cấp ở frame 12 và 18](DOI_CHIEU_GID_12_18_DA_CAP.csv) có tọa độ và kích thước đã chuẩn hóa. Frame 12 có 12 vật và kiểm ghép báo 0 khác biệt. Frame 18 có 9 vật để Minh đối chiếu.
- [SO_ID.csv](../SO_ID.csv) chứa các gid 1–20 và phạm vi quan sát đã kiểm đến frame 18. Minh nối lại các gid có sẵn, cập nhật frame cuối khi vật còn xuất hiện và dùng từ 21 nếu cần thêm gid mới.
- Track gid 3 ở frame 7 và gid 17 ở frame 9 có keyframe nội suy với lần lượt 9 và 3 điểm trong hộp kiểm tra. Đã ghi occlusion=2 và uncertain=có.
