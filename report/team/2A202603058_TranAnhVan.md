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

- **Phase 1:** bản làm việc khúc 12–18 có 64 Shape; bản gốc có 63 Shape. [Hồ sơ kiểm chéo](../../ban_giao/kiem_cheo_van/README.md) lưu số liệu và các phát hiện kỹ thuật.
- **Phase 2:** khúc 12–18 có 13 Track và 2 Shape một frame. Bản làm việc đã được cập nhật để nối Mercedes gid 3 tại frame 16–18 phía khúc Văn; phần frame 18–20 phía Minh chờ đồng bộ; bản gốc không đổi.
- **Frame gối:** frame 12 khớp 12/12. Bản thử của Vũ ghi nhận frame 18 khớp 10/10 khi cả hai khúc đã nối Mercedes. Gói nhận chỉ cập nhật khúc Văn, nên trên nhánh hiện tại frame 18 có 10 vật phía Văn và 9 phía Minh; chờ đồng bộ trước khi nghiệm thu.
- **Kiểm chéo Minh:** hồ sơ AI-assisted của Mercedes và gid 19/20 nằm tại [kiem_cheo_minh](../../ban_giao/kiem_cheo_minh/README.md) và [phiếu kiểm lại](../../ban_giao/kiem_cheo_minh/kiem_lai/README.md). Mercedes đã được nối trong bản làm việc của Văn; phần Minh chờ đồng bộ; các frame gid 19/20 có 3/3/8 điểm vẫn dưới ngưỡng 10 và cần xác nhận của nhóm. Repo chưa ghi lượt kiểm độc lập do Văn trực tiếp xác nhận.

## 4. Bằng chứng

- Phase 1: [bản làm việc](../../nop_bai/p1/2.json), [bản gốc](../../nop_bai/p1/goc/2.json)
- Phase 2: [bản làm việc](../../nop_bai/p2/2.json), [bản gốc](../../nop_bai/p2/goc/2.json)
- Sổ ID: [SO_ID.csv](../../SO_ID.csv). Bản ghép `nop_bai/p2/nhom.json` chờ Vũ tạo sau khi đồng bộ bản Minh.
- Quyết định và kiểm chéo: [QUYET_DINH.md](../../QUYET_DINH.md), [KIEM_CHEO.md](../../KIEM_CHEO.md)

## 5. Ghi chú kỹ thuật

Frame nối cần được so sánh sau mọi lần sửa, vì cùng tâm vẫn có thể đi kèm sai kích thước hoặc thiếu đối tượng. Với vật có ít điểm LiDAR, cần đối chiếu ảnh, lưu số điểm theo frame và thống nhất quy tắc trước khi chốt trạng thái Track. Hồ sơ này được chuẩn bị với hỗ trợ Codex; phần rà độc lập của thành viên cần được xác nhận trước khi gửi LMS.
