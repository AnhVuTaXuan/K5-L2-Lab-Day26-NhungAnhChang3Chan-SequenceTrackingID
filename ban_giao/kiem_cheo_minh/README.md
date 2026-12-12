# Hồ sơ kiểm chéo phần Minh — frame 18–24

Phạm vi Minh phụ trách theo [TEAM.md](../../TEAM.md). Hồ sơ này tập hợp bằng chứng rà kỹ thuật Phase 2, tách riêng khỏi biên bản nối chung tại [kiem_cheo_phase2](../kiem_cheo_phase2/README.md). Việc Minh tự kiểm hoặc Codex rà kỹ thuật không thay thế lượt kiểm chéo độc lập của Văn.

## Trạng thái

- **Phase 1:** KIEM_CHEO.md ghi Văn chưa kiểm chéo độc lập khúc Minh 18–24.
- **Phase 2:** Bản Minh bàn giao tại commit a10c21e có 9 Track và 1 Shape đơn; hồ sơ nhóm ghi frame 18 khớp 9/9 với khúc giữa và bản ghép thử có 20 gid.
- **Còn cần đối chiếu:** Mercedes gid 3 xuất hiện lại ở frame 21 sau đoạn Outside; người xa gid 19 ở frame 19 (3 điểm), gid 20 ở frame 22 (3 điểm) và frame 24 (8 điểm). Các lượt dưới ngưỡng 10 điểm cùng trạng thái cuối chuỗi cần quyết định rõ trước khi chốt.
- **Kiểm chéo độc lập:** chờ Văn rà trực quan và Vũ xác nhận thay đổi ảnh hưởng frame nối 18. Chưa ghi là đã hoàn tất.

## Bằng chứng

- [Biên bản kiểm chéo chung](../../KIEM_CHEO.md)
- [Biên bản nối Phase 2](../kiem_cheo_phase2/README.md)
- [Số điểm trong cuboid cho gid 3, 19, 20](minh_08_10.csv)
- [Script tạo bản thử Mercedes gid 3](thu_gid3.py) — chỉ tạo bản thử trong thư mục đầu ra mới; không sửa bản nộp hoặc goc/.
- [Phiếu kiểm lại sau khi có lượt kiểm độc lập](kiem_lai/README.md)
- [Bàn giao Phase 2 của Minh](../../BAN_GIAO_MINH.md)

## Nguyên tắc ghi nhận

Bảng chọn 10 ca trong ban_giao/duyet_10_ca_minh.json là quyết định của Minh cho phần mình, không phải kết quả kiểm chéo độc lập. Bản thử gid 3 và các điểm thấp được ghi là đề xuất/cần thống nhất; không tự thay thế bản CVAT đã bàn giao.
