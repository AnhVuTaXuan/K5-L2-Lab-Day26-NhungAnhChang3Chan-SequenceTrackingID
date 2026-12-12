# Báo cáo nhóm — Day 26

**Bản nháp báo cáo.** Kết quả kiểm tra và bàn giao tại [biên bản Phase 2](../../ban_giao/kiem_cheo_phase2/README.md).

## 1. Thông tin nhóm

- Tên nhóm: Những Anh Chàng 3 Chân
- Số thành viên: 3
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

Tóm tắt kết quả buổi hiệu chỉnh frame 0 và frame 12 (số điểm bất đồng ban đầu, các quy ước nhóm đã chốt trong `QUYET_DINH.md`).

...

## 3. Số liệu bất đồng trước và sau xử lý

Ghi số dòng trong `khac_biet_p1.csv` và `khac_biet_p2.csv` ở lần ghép đầu tiên và sau khi cả nhóm sửa xong:

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | 0 | 0 | Hai frame gối dùng chung mốc đầu vào. Rà ảnh và LiDAR phát hiện một người thiếu tại frame 18 và bổ sung vào hai bản làm việc. |
| Phase 2 (`khac_biet_p2.csv`) | ... | ... | ... |

Bản ghép Phase 1 tại commit `1b89f01` có 270 Shape trên 25 frame. Các khúc 0–12, 12–18 và 18–24 lần lượt có 176, 64 và 51 Shape trước khi loại hai phần trùng ở frame gối. Xem `KIEM_CHEO.md` để đối chiếu phạm vi rà nội dung.

## 4. Ba ca khó nhất

Nêu 3 trường hợp khó nhất nhóm gặp phải (ghi rõ frame, vật / `gid`, các ý kiến khác nhau, cách nhóm chốt và lý do):

1. ...
2. ...
3. ...

## 5. Trách nhiệm theo phân công

| Thành viên | Khúc | Trách nhiệm |
|---|---|---|
| [Tạ Xuân Anh Vũ](2A202603173_TaXuanAnhVu.md) | 0–12 | Ghép, tự kiểm và tổng hợp biên bản nhóm |
| [Trần Anh Văn](2A202603058_TranAnhVan.md) | 12–18 | Giữ sổ quyết định và đối chiếu hai frame gối |
| [Đinh Hữu Minh](2A202603129_DinhHuuMinh.md) | 18–24 | Nối khúc cuối, tổng hợp sổ gid và kiểm chéo khúc đầu |

Xem [TEAM.md](../../TEAM.md) và [gói bàn giao](../../ban_giao/BAN_GIAO_VU_KHUC_12_18.md) để đối chiếu hồ sơ từng khúc.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

Những quy ước nào nhóm thấy nên bổ sung vào `GUIDELINE.md` hoặc quy trình kiểm chéo để giảm sai lệch giữa các thành viên:

...
