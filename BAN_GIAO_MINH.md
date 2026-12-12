# Đinh Hữu Minh · 2A202603129 · STT 3

## Minh bàn giao Phase 2, frame 18–24

Từ bản ghép Phase 1 tại `1b89f01` và dữ liệu trên `main` tại `3042003`, Minh đã nhập và xuất lại qua CVAT local (task 62). Hai tệp `nop_bai/p2/3.json` và `nop_bai/p2/goc/3.json` giống hệt nhau trước kiểm chéo. Có 9 Track và 1 Shape đơn, tổng số cuboid hiện theo frame lần lượt là 9, 8, 7, 8, 8, 7, 7.

- Frame 18 khớp 9/9 về lớp, gid và toàn bộ 16 giá trị hình học với khúc giữa. Đã đồng bộ kích thước cả đoạn, kể cả gid 2, 11, 12, 13. Gid 15 ở mép trái chỉ hiện tại frame 18 trong khúc Minh.
- Gid 2 kết thúc ở 19, Outside từ 20. Van gid 14 kết thúc ở 22, Outside từ 23.
- Giữ gid 3 cho Mercedes đỗ giữa xe gần và hatchback gid 18. Ảnh 15 và 21–24 cùng vị trí đỗ tương đối, van xanh đi qua che xe. Bản ghép thử giữ khoảng trống 16–20 và nối lại ở 21. Nhờ Văn và Vũ kiểm thêm nhận diện này.
- Gid 19 tại 19 và gid 20 tại 22, 24 lần lượt có 3, 3, 8 điểm trong hộp. Dựa vào ảnh và quỹ đạo, giữ mã với occlusion=2 và uncertain=có. Đây là ước lượng, đặc biệt ở cuối chuỗi. Cần Văn rà trực quan độc lập.

Ghép thử với `tools/ghep.py --track` cho 20 Track, 275 lượt hiện, 0 khác biệt ở frame 12 và 18. Đã đối chiếu lớp, kích thước cố định và khoảng frame của 20 gid với SO_ID.csv. Không cấp mã mới. Vũ phụ trách ghép chính thức và tự kiểm nhóm.

## Hồ sơ

- Phase 1 có 51 Shape sau khi bổ sung gid 15 (gid chỉ điền ở Phase 2). Bản gốc giữ nguyên 50 Shape.
- [Đối chiếu 10 vật](ban_giao/DOI_CHIEU_GID_MINH.csv) · [10 lựa chọn đã duyệt](ban_giao/duyet_10_ca_minh.json) · [Hồ sơ kiểm chéo phần Minh](ban_giao/kiem_cheo_minh/README.md) · [Kiểm lại Vũ](ban_giao/kiem_cheo_vu/kiem_lai_176/README.md)
- [Cách mở trên CVAT](ban_giao/README.md) · [Tự kiểm](ban_giao/tu_kiem_truoc_ban_giao.txt) · [Báo cáo](report/team/2A202603129_DinhHuuMinh.md)
