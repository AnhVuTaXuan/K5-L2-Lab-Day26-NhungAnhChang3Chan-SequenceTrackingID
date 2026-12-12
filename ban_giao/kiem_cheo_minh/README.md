# Hồ sơ kiểm chéo phần Minh — frame 18–24

Phạm vi Minh phụ trách theo [TEAM.md](../../TEAM.md). Bằng chứng rà kỹ thuật Phase 2 được tập hợp tại đây; kiểm tra frame nối chung vẫn ở [kiem_cheo_phase2](../kiem_cheo_phase2/README.md). Lượt rà camera/điểm do Codex hỗ trợ, chưa thay cho xác nhận độc lập trực tiếp của Văn.

## Kết quả rà kỹ thuật

- Bản thử của Vũ báo frame 18 khớp 10/10 sau khi cập nhật cả hai khúc. Gói nhận chỉ kèm khúc Văn; trên nhánh này có 10 vật phía Văn và 9 phía Minh. Chưa xác nhận biên khớp sau khi nhận gói.
- Mercedes gid 3: camera frame 15–24 cho thấy xe đỗ tiếp tục tồn tại khi van xanh đi qua. Hộp ước lượng có 29 điểm ở frame 16 và 0 điểm ở frame 17–20; bản thử nối hai tệp và bật Occluded ở 17–20. Gói nhận cập nhật khúc Văn ở 16–18; phần Minh ở 18–20 chờ nhận bản đã sửa. Bản gốc trong goc/ không đổi.
- Gid 19 frame 19 có 3 điểm; gid 20 frame 22 có 3 điểm và frame 24 có 8 điểm. Các lượt này dưới ngưỡng 10, vẫn cần nhóm quyết định; chưa đánh dấu đạt.
- Kiểm chéo Phase 1 độc lập của Văn đối với khúc Minh vẫn chưa có xác nhận trong repo.

## Bằng chứng

- [Biên bản kiểm chéo chung](../../KIEM_CHEO.md)
- [Biên bản nối Phase 2](../kiem_cheo_phase2/README.md)
- Kết quả ghép thử của Vũ: `ban_giao/kiem_cheo_phase2/ket_qua_ghep_p2.json` chưa có trong gói/nhánh nhận.
- [Bảng điểm gid 3, 19, 20](minh_08_10.csv)
- [Script nối thử gid 3](thu_gid3.py)
- [Phiếu kiểm lại](kiem_lai/README.md)
- [Bàn giao Minh](../../BAN_GIAO_MINH.md)

## Trạng thái

Gói bàn giao chỉ có bản khúc Văn được cập nhật. Bản Minh đồng bộ và bản ghép nhóm chưa có; Vũ cần rà sau khi nhận đủ. Lượt kiểm độc lập của Văn và quyết định nhóm về các frame dưới ngưỡng vẫn đang chờ.
