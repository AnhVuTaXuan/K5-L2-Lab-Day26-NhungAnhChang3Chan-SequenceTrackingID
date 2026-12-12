# Checklist hồ sơ nộp bài — 13/12/2026

## Trạng thái nộp có ghi nhận giới hạn — 13/12/2026

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.

- Car gid 3/frame 7: 9 điểm; Pedestrian gid 17/frame 9: 3 điểm. Đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và cùng Track/gid; không nới hộp để đạt số điểm. Đây là trạng thái ước lượng Phase 2 được nhóm quyết định giữ; không phải Shape quan sát đạt ngưỡng 10 điểm.
- Rà kỹ thuật Phase 1 Minh: 33/33 Shape có 32–14046 điểm, tâm XY trong 20,51377–31,80267 m; frame nối 18 khớp 6/6 Shape. Bằng chứng: `ban_giao/kiem_cheo_minh/kiem_lai/RA_KY_THUAT_20261213.md` và CSV đi kèm.
- Kiểm tra tự động không thay thế kiểm chéo trực quan về lớp, độ khít, đáy, hướng và camera visibility. Phần kiểm chéo trực quan độc lập chưa có xác nhận; không đánh dấu hoàn tất C5.
- Hồ sơ ghi đầy đủ hạn chế để Coach đánh giá. Chưa có mức trừ điểm cố định cho hai ca này trong rubric.
- Mỗi thành viên tự nộp link repo trên LMS. Chưa có bằng chứng xác nhận đã nộp LMS. Email cá nhân chưa cung cấp, theo yêu cầu để bổ sung sau của Vũ.

## Tệp đã có

- TEAM.md; QUYET_DINH.md; SO_ID.csv; KIEM_CHEO.md.
- Hai phase đều có 1.json, 2.json, 3.json, nhom.json và goc/1.json, goc/2.json, goc/3.json.
- Báo cáo nhóm và ba báo cáo cá nhân theo MSSV. MSSV_HoTen.md là mẫu, không phải báo cáo còn thiếu của một thành viên.
- Biên bản ghép và mã băm, bằng chứng kiểm lại kỹ thuật.

## Các bước bên ngoài hồ sơ

- Thành viên tự nộp LMS; thời hạn theo thông báo Coach thực tế.
- Vũ đã thông báo Coach cho phép nhóm 3 và hỗ trợ AI; đây là thông tin do Vũ cung cấp, không phải xác nhận Coach về ngoại lệ 1–9 điểm.
- Việc chấp nhận bản hiện tại để nộp không thay thế nghiệm thu chất lượng hoặc xác nhận kiểm chéo trực quan.

## Quyết định chốt bản nộp của Vũ — 13/12/2026

Sau khi mở task P2 0–12 trên CVAT và xác nhận hai đối tượng có ít điểm, Vũ yêu cầu giữ nguyên Car gid 3/frame 7 (9 điểm) và Pedestrian gid 17/frame 9 (3 điểm), ghi rõ trong báo cáo và chốt bản nộp hiện tại. Giữ hình học, cùng Track/gid, uncertain=có và Occluded=false theo bản repo; không thay đổi annotation trong lần chốt này. Số điểm là kết quả đo PCD đã lưu, không phải số đếm mới trên CVAT.

Hai frame vẫn dưới ngưỡng 10 điểm. Cách biểu diễn Phase 2 đã được nhóm chốt theo GUIDELINE.md; không còn mục chờ Coach duyệt riêng. Kiểm chéo trực quan độc lập vẫn có giới hạn như đã công bố.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
