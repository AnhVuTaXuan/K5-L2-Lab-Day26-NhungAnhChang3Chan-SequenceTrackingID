# Đinh Hữu Minh · 2A202603129 · STT 3

## Bản Minh bàn giao

Phase 1 khúc 18–24, hiệu chỉnh frame 0/12, Phase 2 nháp và sổ ID tại commit a10c21e; các bản gốc cá nhân được lưu trong nop_bai/p1/goc/ và nop_bai/p2/goc/.

## Kết quả rà lại sau bàn giao

- Mercedes gid 3 đã được nối qua frames 16–20 trong các tệp Phase 2 làm việc; giữ nguyên kích thước và bật Occluded frames 17–20. Frame 18 khớp 7/7 vật trong phạm vi 40 m giữa khúc Văn và Minh.
- Hai người gid 19/20 có tâm cách gốc 47,6–49,8 m ở frames 17–24, vượt giới hạn 40 m. Đã bỏ khỏi nop_bai/p2/2.json, nop_bai/p2/3.json, bản ghép Phase 2 và SO_ID.csv; các tệp gốc cá nhân không sửa.
- 24 shape records có tâm ngoài 40 m đã được loại khỏi các bản Phase 1 làm việc; goc/ giữ nguyên.
- Bản ghép Phase 2 hiện có 17 Track (gid 1–17), 256 Track-frame đang hoạt động, frame 12 khớp 12/12, frame 18 khớp 7/7, 0 khác biệt ở biên. Phiếu ghép/checksum tại ban_giao/kiem_cheo_phase2/ket_qua_ghep_p2.json.

Bản đồng bộ đã được push lên main tại commit `aaa0941`. Rà kỹ thuật có hỗ trợ Codex; Văn chưa xác nhận lượt kiểm độc lập trực tiếp. Hai keyframe gid 3/frame 7 và gid 17/frame 9 có 9/3 điểm, chưa nghiệm thu ngưỡng 10 điểm; xem biên bản rà kỹ thuật. Ngoại lệ nhóm 3 và sử dụng AI đã được Vũ báo Coach duyệt, nhưng tài liệu RULES.md/SUBMISSION.md trong repo vẫn nêu quy định khác; cần lưu xác nhận Coach trước khi nộp public. Mỗi thành viên vẫn tự nộp link repo trên LMS.

## Trạng thái nộp có ghi nhận giới hạn — 13/12/2026

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.

- Car gid 3/frame 7: 9 điểm; Pedestrian gid 17/frame 9: 3 điểm. Đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và cùng Track/gid; không nới hộp để đạt số điểm. Đây là trạng thái ước lượng Phase 2 được nhóm quyết định giữ; không phải Shape quan sát đạt ngưỡng 10 điểm.
- Rà kỹ thuật Phase 1 Minh: 33/33 Shape có 32–14046 điểm, tâm XY trong 20,51377–31,80267 m; frame nối 18 khớp 6/6 Shape. Bằng chứng: `ban_giao/kiem_cheo_minh/kiem_lai/RA_KY_THUAT_20261213.md` và CSV đi kèm.
- Kiểm tra tự động không thay thế kiểm chéo trực quan về lớp, độ khít, đáy, hướng và camera visibility. Phần kiểm chéo trực quan độc lập chưa có xác nhận; không đánh dấu hoàn tất C5.
- Hồ sơ ghi đầy đủ hạn chế để Coach đánh giá. Chưa có mức trừ điểm cố định cho hai ca này trong rubric.
- Mỗi thành viên tự nộp link repo trên LMS. Chưa có bằng chứng xác nhận đã nộp LMS. Email cá nhân chưa cung cấp, theo yêu cầu để bổ sung sau của Vũ.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
