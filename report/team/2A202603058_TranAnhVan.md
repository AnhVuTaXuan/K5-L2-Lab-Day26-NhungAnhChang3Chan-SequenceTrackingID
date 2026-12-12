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
- **Phase 2:** khúc 12–18 hiện còn 10 Track và 2 Shape một frame sau khi lọc các nhãn ngoài 40 m. Bản khúc Văn đã nối Mercedes gid 3 ở frame 16–18; đoạn 18–20 phía Minh chờ đồng bộ từ bản của nhóm. Bản gốc không đổi.
- **Frame gối:** frame 12 khớp 12/12. Theo hồ sơ bản local của Vũ, sau khi đồng bộ các khúc và lọc ngoài 40 m, frame 18 khớp 7/7. Gói chỉ chứa phần Văn; kết quả này chưa phải kết quả ghép của nhánh hiện tại, cần Vũ/Minh đồng bộ các khúc còn lại.
- **Kiểm chéo Minh:** hồ sơ AI-assisted của Mercedes và gid 19/20 nằm tại [kiem_cheo_minh](../../ban_giao/kiem_cheo_minh/README.md) và [phiếu kiểm lại](../../ban_giao/kiem_cheo_minh/kiem_lai/README.md). Mercedes đã được nối trong bản làm việc; các nhãn tâm ngoài 40 m đã bị loại khỏi P1/P2 làm việc; goc/ giữ nguyên. Repo chưa ghi lượt kiểm độc lập do Văn trực tiếp xác nhận.

## 4. Bằng chứng

- Phase 1: [bản làm việc](../../nop_bai/p1/2.json), [bản gốc](../../nop_bai/p1/goc/2.json)
- Phase 2: [bản làm việc](../../nop_bai/p2/2.json), [bản gốc](../../nop_bai/p2/goc/2.json)
- Tracking ghép: `nop_bai/p2/nhom.json` chờ nhóm đồng bộ và tạo bản cuối. [SO_ID.csv](../../SO_ID.csv) hiện trên nhánh chưa được thay bằng sổ 17 gid của bản local Vũ.
- Quyết định và kiểm chéo: [QUYET_DINH.md](../../QUYET_DINH.md), [KIEM_CHEO.md](../../KIEM_CHEO.md)

## 5. Ghi chú kỹ thuật

Frame nối cần được so sánh sau mọi lần sửa, vì cùng tâm vẫn có thể đi kèm sai kích thước hoặc thiếu đối tượng. Với vật có ít điểm LiDAR, cần đối chiếu ảnh, lưu số điểm theo frame và thống nhất quy tắc trước khi chốt trạng thái Track. Hồ sơ này được chuẩn bị với hỗ trợ Codex; phần rà độc lập của thành viên cần được xác nhận trước khi gửi LMS.
