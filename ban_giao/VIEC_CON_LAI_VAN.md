# Trạng thái bàn giao Văn — cập nhật 13/12/2026

Văn đã push phần khúc 12–18 lên nhánh `van` tại commit `3b507db`. Hai tệp `nop_bai/p1/2.json` và `nop_bai/p2/2.json` hiện trùng checksum với bản đồng bộ nhóm. Commit này đã được fast-forward vào nhánh `main` local trước khi chuẩn bị phần ghép nhóm.

## Trạng thái bản đồng bộ nhóm

- Phase 1: 249 Shape trên 25 frame; đã loại 24 shape records có tâm ngoài 40 m khỏi các tệp làm việc; bản gốc giữ nguyên.
- Phase 2: 17 Track (gid 1–17), 256 lượt Track-frame hoạt động và 269 shape records gồm Outside. Frame 12 khớp 12/12, frame 18 khớp 7/7 theo phạm vi 40 m; checksum các chunk khớp biên bản ghép.
- P2/2 và P2/3 nối Mercedes gid 3 qua frames 16–20. `SO_ID.csv` có 17 gid.
- Bản gốc trong `goc/` không bị sửa.

## Việc còn cần người rà

- Vũ thông báo Văn đã ủy quyền xử lý phần kiểm chéo. Codex đã kiểm lại kỹ thuật 33 Shape Phase 1 Minh ngày 13/12/2026: tất cả đạt ngưỡng điểm và khoảng cách XY; frame nối 18 khớp 6/6 Shape. Xem `kiem_cheo_minh/kiem_lai/RA_KY_THUAT_20261213.md`. Kiểm tra trực quan trên CVAT chưa được xác nhận.
- Rà kỹ thuật PCD/ảnh xác nhận gid 3/frame 7 có 9 điểm và gid 17/frame 9 có 3 điểm. Hai frame chưa đạt ngưỡng 10 điểm nếu coi là quan sát hợp lệ; nhóm đã chốt giữ trạng thái ước lượng Phase 2 theo quy định xử lý ca chưa có trong guideline. Chi tiết tại `ban_giao/kiem_cheo_phase2/RA_SOAT_KY_THUAT_KEYFRAME_THUA.md`.
- Mỗi thành viên tự nộp link repo nhóm trên LMS.

Hồ sơ này ghi trạng thái tệp và việc còn chờ, không thay cho xác nhận kiểm tra trực tiếp của Văn.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
