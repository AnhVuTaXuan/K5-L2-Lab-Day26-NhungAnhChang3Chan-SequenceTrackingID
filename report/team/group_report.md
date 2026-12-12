# Báo cáo nhóm — Day 26

**Bản đồng bộ đã push lên main tại commit `7acfa9c`.** Số liệu bên dưới phản ánh các tệp nhóm hiện hành; bản gốc trong goc/ được giữ nguyên.

## 1. Thông tin nhóm

- Nhóm: Những Anh Chàng 3 Chân, K5-L2
- Thành viên: Tạ Xuân Anh Vũ (2A202603173), Trần Anh Văn (2A202603058), Đinh Hữu Minh (2A202603129)
- Khúc và vai trò: xem TEAM.md.

## 2. Kết quả ghép

| Phase | Kết quả hiện tại | Đối chiếu |
|---|---|---|
| Phase 1 | 249 Shape trên 25 frame | 0 khác biệt ở frame nối; loại nhãn có tâm ngoài 40 m theo quy ước đo tâm |
| Phase 2 | 17 Track (gid 1–17), 256 Track-frame đang hoạt động | 0 khác biệt; frame 12 khớp 12/12, frame 18 khớp 7/7 |
| Sổ ID | 17 gid, liên tục từ 1 đến 17 | gid và khoảng frame đầu/cuối khớp Track ghép |

Bản ghép Phase 1: nop_bai/p1/nhom.json. Bản ghép Phase 2: nop_bai/p2/nhom.json. Phiếu ghép, checksum và CSV nối nằm trong ban_giao/kiem_cheo_phase1/ và ban_giao/kiem_cheo_phase2/.

## 3. Các quyết định và hiệu chỉnh

1. Bổ sung Pedestrian gid 15 tại frame 18; khối có 32 điểm và được đánh dấu truncated/occluded theo biên ảnh.
2. Nối Mercedes gid 3 qua frames 16–20; giữ một Track và bật Occluded frames 17–20.
3. Loại các tâm ngoài 40 m khỏi các bản làm việc: 15 cuboid Pedestrian gid 19/20, Van ở frame 1, và Car gid 18 tại frames 18–24. SO_ID.csv hiện còn 17 gid. Bản goc/ giữ nguyên.
4. Áp dụng đo khoảng cách ngang từ gốc đến tâm theo quyết định nhóm; gid 14 bắt đầu ở frame 2.

Hai frame thưa điểm đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và cùng Track/gid: Car gid 3 frame 7 có 9 điểm; Pedestrian gid 17 frame 9 có 3 điểm. Bỏ thuộc tính occlusion ở hai frame vì dưới 10 điểm. Ngoài hai frame thưa điểm nêu trên, các keyframe P2 còn lại không bị đánh dấu Occluded có ít nhất 12 điểm; P1 thấp nhất 11 điểm.

## 4. Kiểm chéo và giới hạn

- Ghép Phase 1/2 và tự kiểm cấu trúc không báo sai khác ở frame nối.
- Các bản làm việc và một phần hồ sơ rà được chuẩn bị với hỗ trợ Codex; Văn cần trực tiếp rà bằng chứng trước khi xác nhận kiểm chéo độc lập phần Minh.
- Lấy bản mới nhất từ nhánh main; các gói ZIP bàn giao cũ không đại diện cho trạng thái hiện tại.
- Bản đồng bộ đã được push lên main tại commit `7acfa9c`; từng thành viên tự nộp link repo nhóm trên LMS. Hai keyframe thưa điểm đã được nhóm chốt giữ; lượt kiểm chéo độc lập trực tiếp của Văn chưa được xác nhận.

## 5. Bài học

Dùng thống nhất một cách đo phạm vi 40 m; đo điểm trong cuboid và đối chiếu camera trước khi kết luận che khuất; giữ nguyên bản gốc cá nhân để chấm phần độc lập.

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
