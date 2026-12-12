# Báo cáo cá nhân — Tạ Xuân Anh Vũ — 2A202603173

**Bản hoàn thiện để nhóm duyệt trước khi push và nộp LMS.**

## 1. Thông tin thành viên

- Họ tên: Tạ Xuân Anh Vũ
- MSSV: 2A202603173
- Email: Chưa cung cấp
- STT: 1
- Khúc phụ trách: frame 0–12
- Vai trò: Trưởng nhóm, ghép và tự kiểm hai phase, giữ biên bản và tổng hợp báo cáo nhóm

## 2. Phần việc theo phân công

Theo [TEAM.md](../../TEAM.md), Vũ phụ trách khúc frame 0–12 và tổng hợp sản phẩm nhóm. Các tệp goc giữ bản xuất ban đầu; những chỉnh sửa sau rà được lưu trong tệp làm việc.

## 3. Kết quả

- **Hiệu chỉnh:** có 11 khối ở frame 0 và 11 khối ở frame 12; các lựa chọn và cách đo được ghi trong [QUYET_DINH.md](../../QUYET_DINH.md).
- **Phase 1:** bản làm việc của khúc Vũ có 175 Shape; bản gốc có 213. Bản ghép nhóm hiện có 249 Shape trên 25 frame sau khi loại các khối ngoài 40 m.
- **Kiểm chéo:** [hồ sơ của Minh](../../ban_giao/kiem_cheo_vu/README.md) ghi nhận VU-QC01–08 và kết quả kiểm lại 176 Shape. Rà lại đã đóng các mục trong phạm vi, đồng thời ghi giới hạn khi thiếu pose cảm biến theo frame.
- **Phase 2:** khúc 0–12 có 17 Track. Bản ghép local hiện có 17 Track và 256 lượt Track-frame đang hoạt động; frame 12 khớp 12/12, frame 18 khớp 7/7 sau khi bỏ hai đối tượng ngoài 40 m. Kết quả chi tiết ở [biên bản Phase 2](../../ban_giao/kiem_cheo_phase2/README.md) và [kết quả ghép](../../ban_giao/kiem_cheo_phase2/ket_qua_ghep_p2.json).
- **Còn cần xử lý:** các nhãn có tâm ngoài 40 m đã bị loại khỏi P1/P2 làm việc và SO_ID. 24 shape records có tâm ngoài 40 m đã bị loại khỏi P1 làm việc; goc/ giữ nguyên.

## 4. Bằng chứng

- Phase 1: [bản làm việc](../../nop_bai/p1/1.json), [bản gốc](../../nop_bai/p1/goc/1.json)
- Phase 2: [bản làm việc](../../nop_bai/p2/1.json), [bản gốc](../../nop_bai/p2/goc/1.json)
- Ghép Phase 2: [bản nhóm](../../nop_bai/p2/nhom.json), [SO_ID.csv](../../SO_ID.csv)
- Kiểm chéo: [KIEM_CHEO.md](../../KIEM_CHEO.md), [hồ sơ Vũ](../../ban_giao/kiem_cheo_vu/README.md)

## 5. Tự đánh giá

Việc kiểm tra hai frame nối sau mỗi lần cập nhật giúp phát hiện các vật bị thiếu dù phép ghép hình học không báo sai khác. Với các đoạn ít điểm, cần ghi rõ số điểm, mức chắc chắn và quyết định của nhóm; không để uncertain thay cho ngưỡng trong guideline.

Codex hỗ trợ rà dữ liệu, nối thử gid 3, chạy công cụ ghép, kiểm tra các khoảng frame và cập nhật hồ sơ. Bản đồng bộ đã push lên main tại commit `aaa0941`; hai keyframe thưa điểm đã được nhóm chốt giữ; lượt kiểm độc lập trực tiếp của Văn chưa được xác nhận.

## Trạng thái nộp có ghi nhận giới hạn — 13/12/2026

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.

- Car gid 3/frame 7: 9 điểm; Pedestrian gid 17/frame 9: 3 điểm. Đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và cùng Track/gid; không nới hộp để đạt số điểm. Đây là trạng thái ước lượng Phase 2 được nhóm quyết định giữ; không phải Shape quan sát đạt ngưỡng 10 điểm.
- Rà kỹ thuật Phase 1 Minh: 33/33 Shape có 32–14046 điểm, tâm XY trong 20,51377–31,80267 m; frame nối 18 khớp 6/6 Shape. Bằng chứng: `ban_giao/kiem_cheo_minh/kiem_lai/RA_KY_THUAT_20261213.md` và CSV đi kèm.
- Kiểm tra tự động không thay thế kiểm chéo trực quan về lớp, độ khít, đáy, hướng và camera visibility. Phần kiểm chéo trực quan độc lập chưa có xác nhận; không đánh dấu hoàn tất C5.
- Hồ sơ ghi đầy đủ hạn chế để Coach đánh giá. Chưa có mức trừ điểm cố định cho hai ca này trong rubric.
- Mỗi thành viên tự nộp link repo trên LMS. Chưa có bằng chứng xác nhận đã nộp LMS. Email cá nhân chưa cung cấp, theo yêu cầu để bổ sung sau của Vũ.

## Quyết định chốt bản nộp của Vũ — 13/12/2026

Sau khi mở task P2 0–12 trên CVAT và xác nhận hai đối tượng có ít điểm, Vũ yêu cầu giữ nguyên Car gid 3/frame 7 (9 điểm) và Pedestrian gid 17/frame 9 (3 điểm), ghi rõ trong báo cáo và chốt bản nộp hiện tại. Giữ hình học, cùng Track/gid, uncertain=có và Occluded=false theo bản repo; không thay đổi annotation trong lần chốt này. Số điểm là kết quả đo PCD đã lưu, không phải số đếm mới trên CVAT.

Hai frame vẫn dưới ngưỡng 10 điểm. Cách biểu diễn Phase 2 đã được nhóm chốt theo GUIDELINE.md; không còn mục chờ Coach duyệt riêng. Kiểm chéo trực quan độc lập vẫn có giới hạn như đã công bố.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
