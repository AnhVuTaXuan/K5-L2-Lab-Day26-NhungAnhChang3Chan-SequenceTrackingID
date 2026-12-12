# Báo cáo cá nhân — Trần Anh Văn — 2A202603058

**Bản hoàn thiện để nhóm duyệt trước khi push và nộp LMS.**

## 1. Thông tin thành viên

- Họ tên: Trần Anh Văn
- MSSV: 2A202603058
- Email: Chưa cung cấp
- STT: 2
- Khúc phụ trách: frame 12–18
- Vai trò: Giữ sổ quyết định và kiểm chéo khúc Minh theo phân công

## 2. Phần việc theo phân công

Theo [TEAM.md](../../TEAM.md), phạm vi Văn phụ trách là frame 12–18. Bản hiện hành và bản gốc được giữ riêng trong nop_bai; trạng thái kiểm tra được ghi theo bằng chứng trong biên bản chung, không suy ra việc kiểm độc lập từ tên người được phân công.

## 3. Kết quả và hồ sơ

- **Phase 1:** bản làm việc khúc 12–18 hiện có 59 Shape sau khi loại 5 khối có tâm ngoài 40 m; bản gốc giữ 63 Shape. [Hồ sơ kiểm chéo](../../ban_giao/kiem_cheo_van/README.md) lưu số liệu và các phát hiện kỹ thuật.
- **Phase 2:** khúc 12–18 hiện còn 10 Track và 2 Shape một frame sau khi lọc các nhãn ngoài 40 m. Bản làm việc đã được cập nhật để nối Mercedes gid 3 qua khoảng frame 16–20; bản gốc không đổi.
- **Frame gối:** frame 12 khớp 12/12. Sau khi nối Mercedes gid 3 và bỏ hai người ngoài 40 m, frame 18 khớp 7/7 vật trong phạm vi giữa hai khúc. Bảng sai khác của bản ghép không còn dòng nào.
- **Kiểm chéo Minh:** hồ sơ AI-assisted của Mercedes và gid 19/20 nằm tại [kiem_cheo_minh](../../ban_giao/kiem_cheo_minh/README.md) và [phiếu kiểm lại](../../ban_giao/kiem_cheo_minh/kiem_lai/README.md). Mercedes đã được nối trong bản làm việc; các nhãn tâm ngoài 40 m đã bị loại khỏi P1/P2 làm việc; goc/ giữ nguyên. Repo chưa ghi lượt kiểm độc lập do Văn trực tiếp xác nhận.

## 4. Bằng chứng

- Phase 1: [bản làm việc](../../nop_bai/p1/2.json), [bản gốc](../../nop_bai/p1/goc/2.json)
- Phase 2: [bản làm việc](../../nop_bai/p2/2.json), [bản gốc](../../nop_bai/p2/goc/2.json)
- Tracking ghép: [nop_bai/p2/nhom.json](../../nop_bai/p2/nhom.json), [SO_ID.csv](../../SO_ID.csv)
- Quyết định và kiểm chéo: [QUYET_DINH.md](../../QUYET_DINH.md), [KIEM_CHEO.md](../../KIEM_CHEO.md)

## 5. Ghi chú kỹ thuật

Frame nối cần được so sánh sau mọi lần sửa, vì cùng tâm vẫn có thể đi kèm sai kích thước hoặc thiếu đối tượng. Với vật có ít điểm LiDAR, cần đối chiếu ảnh, lưu số điểm theo frame và thống nhất quy tắc trước khi chốt trạng thái Track. Hồ sơ này được chuẩn bị với hỗ trợ Codex; phần rà độc lập của thành viên cần được xác nhận trước khi gửi LMS.

## Trạng thái nộp có ghi nhận giới hạn — 13/12/2026

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.

- Car gid 3/frame 7: 9 điểm; Pedestrian gid 17/frame 9: 3 điểm. Đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và cùng Track/gid; không nới hộp để đạt số điểm. Đây là trạng thái ước lượng Phase 2 được nhóm quyết định giữ; không phải Shape quan sát đạt ngưỡng 10 điểm.
- Rà kỹ thuật Phase 1 Minh: 33/33 Shape có 32–14046 điểm, tâm XY trong 20,51377–31,80267 m; frame nối 18 khớp 6/6 Shape. Bằng chứng: `ban_giao/kiem_cheo_minh/kiem_lai/RA_KY_THUAT_20261213.md` và CSV đi kèm.
- Kiểm tra tự động không thay thế kiểm chéo trực quan về lớp, độ khít, đáy, hướng và camera visibility. Phần kiểm chéo trực quan độc lập chưa có xác nhận; không đánh dấu hoàn tất C5.
- Hồ sơ ghi đầy đủ hạn chế để Coach đánh giá. Chưa có mức trừ điểm cố định cho hai ca này trong rubric.
- Mỗi thành viên tự nộp link repo trên LMS. Chưa có bằng chứng xác nhận đã nộp LMS. Email cá nhân chưa cung cấp, theo yêu cầu để bổ sung sau của Vũ.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
