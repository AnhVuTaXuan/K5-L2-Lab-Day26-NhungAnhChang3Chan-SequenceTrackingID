# Bàn giao phần Minh — Day26

- Đinh Hữu Minh — 2A202603129 — STT 3 — frame 18–24, bao gồm hai đầu.
- Phase 1 hiện tại: 50 cuboid, 7 frame. Số khối ở 18–24 lần lượt: 8, 7, 7, 8, 7, 7, 6.
- Task đã nhập thành công: http://localhost:8080/tasks/56
- Tệp hiện tại: `nop_bai/p1/3.json`. Bản xuất nguyên vẹn từ CVAT đã lưu tại `nop_bai/p1/goc/3.json`, giống bản hiện tại; giữ nguyên từ đây.
- Hiệu chỉnh độc lập: `hieu_chinh/3.json` có 11 khối frame 0 và 11 khối frame 12. Đây là bản đề xuất để so nhóm, chưa phải đồng thuận. Task hiệu chỉnh: http://localhost:8080/tasks/60.
- Tracking nháp: 9 vật, kích thước giữ ổn định; gid để trống. Bản nháp ở `ban_giao/3_p2_nhap_chua_gid.json`, task http://localhost:8080/tasks/59/jobs/58.
- Bảng đối chiếu: `ban_giao/DOI_CHIEU_GID_MINH.csv`; khóa local chỉ để nhận diện vật, không thay cho gid.

## Cần nhận từ nhóm để chốt

1. Văn: JSON Phase 1/Phase 2 hoặc backup của khúc 12–18; gid tương ứng từng vật tại frame 18; dải số đã cấp.
2. Vũ: đã có JSON Phase 1 khúc 0–12 từ commit 0225330; đã kiểm lại bản 176 Shape tại 4f5c3ad, đóng VU-QC01–08 theo báo cáo mới; còn bảng gid/người cấp và bản ghép Phase 1 của nhóm.
3. Thông tin nhóm: TEAM.md đã có họ tên/MSSV đủ ba người từ commit 0225330; còn các quyết định đã thống nhất ở frame 0 và 12.

Sau khi nhận đủ: đối chiếu gid, cập nhật SO_ID.csv bằng thông tin thực tế, xuất `nop_bai/p2/3.json` và `nop_bai/p2/goc/3.json`, rà các frame nối 12/18 trong bản ghép rồi ghi kết quả. Chưa có bàn giao gid nên chưa tạo các tệp Phase 2 cuối cùng.

## Các ca cần nhóm xem

- Xe van xanh chỉ còn trong camera đến frame 22; đặt Outside ở 23 trong bản tracking nháp.
- Xe con đen sát trái: Minh duyệt 2B, gán 18–19 và Outside tại 20.
- Mercedes chỉ đủ điểm quan sát từ frame 21 trong đoạn Minh. Cần đối chiếu với Văn trước khi coi là vật mới.
- Hai người ở xa: một người không đủ 10 điểm ở 19; người còn lại không đủ ở 22 và 24. Bản tracking nháp giữ nhận diện; đã rà rộng còn 3/5/9 điểm: bản nháp dùng occlusion=2 và uncertain=có, không ghi khuất hoàn toàn; bỏ Outside tại 24. Cần đối chiếu quy ước với nhóm khi ghép.
- Cụm mảnh gần xe buýt là cột biển báo, đã loại khỏi danh sách người.
- Xe buýt lớn và xe đạp dựng không người nằm ngoài năm lớp gán của guideline, không đổi thành Truck/Cyclist.
- Minh duyệt 9B: đo theo tâm; tâm van frame 0 ước lượng ngoài 40 m, không thêm van ở frame 0.
- Minh duyệt 10A: đã thêm hai Pedestrian cạnh cây ở frame 12, lần lượt 96 và 90 điểm trong khối đề xuất; vẫn cần so bản độc lập của nhóm.

## Công cụ nhóm ba người

Đã bổ sung cấu hình 0–12 / 12–18 / 18–24 vào tools/ghep.py và tùy chọn --so-nguoi 3 trong tools/kiem_tra.py. Kiểm thử ghép giả trong bộ nhớ đạt đủ 25 frame, không trùng frame gối; cấu hình 4–6 vẫn hoạt động.

```powershell
python tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
python tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
python -X utf8 tools/kiem_tra.py --phase 2 --so-nguoi 3
```

Minh vẫn gán cả frame 18; bản ghép dùng frame 18 của Văn và lấy 19–24 từ Minh. Đợt bàn giao này gồm Phase 1 cá nhân và tracking nháp; chưa nộp form/LMS, chưa xác nhận nhóm đạt kiểm tra cuối.

## Minh duyệt 10 ca ngày 12/12/2026

Lựa chọn: 1A, 2B, 3A, 4A, 5A, 6A, 7A, 8A, 9B, 10A. Nội dung chi tiết trong QUYET_DINH.md và ban_giao/duyet_10_ca_minh.json. Phase 1 đoạn 18–24 vẫn 50 Shape; bản gốc trong goc/ giữ nguyên. Hiệu chỉnh hiện có 11 Shape tại mỗi frame 0 và 12.


## Cách các thành viên lấy bài

Chạy `git pull origin main`, sau đó lấy hai tệp Phase 1 của Minh trong `nop_bai/p1/`. Bản tracking chưa chốt nằm riêng trong `ban_giao/`, không dùng thay JSON Phase 2 cuối cùng. Các liên kết localhost chỉ mở trên máy Minh; dữ liệu JSON trong repo là phần bàn giao dùng chung.


## Kết quả Minh kiểm chéo Vũ

Đã kiểm lại bản 176 Shape của Vũ tại 4f5c3ad và đóng VU-QC01–08 trong phạm vi đã nêu. Xem [biên bản kiểm lại](ban_giao/KIEM_LAI_VU_176.md). Bài và goc của Vũ giữ nguyên; còn chờ bài Văn, bản ghép Phase 1 và bàn giao gid để kiểm nối/tracking.


## Kiểm tra cuối trước bàn giao

Xem [hướng dẫn nhận và mở bài trên máy khác](ban_giao/README.md), [danh mục mã băm](ban_giao/danh_muc_ban_giao_minh.json) và [kết quả tự kiểm](ban_giao/tu_kiem_truoc_ban_giao.txt). Công cụ đóng gói cá nhân đã được kiểm tra trên cả P1, Track nháp và hiệu chỉnh; không thay đổi dữ liệu nguồn. Tự kiểm nhóm hiện còn 3 lỗi Phase 1 và 13 lỗi Phase 2 do thiếu sản phẩm/chốt dữ liệu nhóm; chưa được coi là bản nộp cuối.
