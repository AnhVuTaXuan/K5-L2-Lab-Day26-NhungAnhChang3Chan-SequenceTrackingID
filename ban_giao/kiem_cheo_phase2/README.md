# Biên bản kiểm tra nối Phase 2

## Bản ghép local hiện tại

Bản nop_bai/p2/nhom.json được tạo từ ba khúc bằng tools/ghep.py --track. Có **17 Track (gid 1–17)**, **256 lượt Track-frame đang hoạt động** và 269 shape record trong JSON (bao gồm shape Outside). Báo cáo nối có **0 khác biệt**. Frame 12 khớp 12/12; frame 18 khớp 7/7 sau khi loại hai người ngoài phạm vi 40 m. Chi tiết và checksum ở ket_qua_ghep_p2.json; CSV sai khác ở khac_biet_p2.csv.

## Các quyết định kỹ thuật

- Mercedes gid 3 được nối liên tục qua frames 16–20; bật Occluded trong frames 17–20 theo quan sát camera và point cloud. Bản gốc trong goc/ không đổi.
- Dùng khoảng cách tâm XY đến gốc theo QUYET_DINH.md. Loại Van ở frame 1 và Car gid 18 (tâm 40,04 m) khỏi P1 làm việc; bỏ gid 18/19/20 khỏi Phase 2 và SO_ID. Gid 14 bắt đầu ở frame 2. Bản gốc giữ nguyên.
- Các cuboid có tâm ngoài 40 m đã được loại khỏi các tệp Phase 1 làm việc; goc/ giữ nguyên.

Rà lại PCD xác nhận Car gid 3 frame 7 có 9 điểm và Pedestrian gid 17 frame 9 có 3 điểm. Hai keyframe đã tắt Occluded ngày 13/12/2026; giữ uncertain=có và liên kết Track, nhưng chưa được nghiệm thu ngưỡng 10 điểm; lần rà camera không có hiệu chuẩn/lớp phủ để xác nhận chắc mức che khuất. Xem [biên bản rà kỹ thuật](RA_SOAT_KY_THUAT_KEYFRAME_THUA.md).

## Tình trạng duyệt

Bản ghép đồng bộ được dựng từ ba chunk; báo cáo rà kỹ thuật có hỗ trợ Codex. Văn chưa xác nhận kiểm chéo độc lập trực tiếp; hai keyframe thưa điểm được ghi riêng là chưa nghiệm thu theo ngưỡng 10 điểm.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
