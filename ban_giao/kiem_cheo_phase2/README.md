# Biên bản kiểm tra nối Phase 2

Theo phân công, Vũ phụ trách khúc 0–12, Văn phụ trách khúc 12–18 và Minh phụ trách khúc 18–24. Nguồn đối chiếu gồm hai bản Phase 2 ở commit `0c71676` và bản tracking nháp `3_p2_nhap_chua_gid.json` của Minh. Phạm vi, người rà và nguồn dữ liệu được ghi tại [biên bản chung](../../KIEM_CHEO.md).

| Phạm vi theo phân công | Đã kiểm | Kết quả |
|---|---|---|
| Khúc 0–12 | 17 Track, gid trong từng frame, kích thước trên keyframe nhìn thấy | Gid hợp lệ và không trùng trong một frame. Kích thước cố định theo từng Track. |
| Khúc 12–18 | 13 Track và 2 Shape một frame, gid trong từng frame, kích thước trên keyframe nhìn thấy | Gid hợp lệ và không trùng trong một frame. Kích thước cố định theo từng Track. |
| Frame 12 | 12 vật của Vũ và 12 vật của khúc giữa | Cả 12 cặp khớp lớp, gid và hình học. |
| Frame 18 | 9 vật bàn giao và 8 vật trong bản nháp của Minh | 8 cặp khớp lớp, tâm và hướng. Cả 8 cặp chờ điền gid ở bản nháp Minh. Thiếu người ở mép trái tương ứng gid 15. |

## Chênh lệch ghi nhận trước bản Phase 2 chính thức của Minh

- Bổ sung hoặc đối chiếu lại người sát mép trái ở frame 18, gid 15, gần tâm XY (24,98; 8,68) m trong bản Phase 1 đã chốt.
- So và thống nhất kích thước ở bốn cặp có chênh lệch trên 15%. Gid 2 lệch 17,34%, gid 11 lệch 46,16%, gid 12 lệch 21,43% và gid 13 lệch 16,07%. Tỷ lệ là chênh lệch lớn nhất trên ba trục kích thước so với cạnh ngắn hơn của mỗi cặp. Đây là kết quả so với bản nháp của Minh.
- Khi có bản `nop_bai/p2/3.json`, kiểm lại lớp, gid, kích thước và hướng ở frame 18 bằng bản mới. Rà trạng thái ra khỏi vùng hoặc che khuất của các vật gián đoạn trước khi chốt.

[Bảng đối chiếu từng vật ở frame 12 và 18](chi_tiet_frame_goi.csv) · [Bảng gid đã cấp](../DOI_CHIEU_GID_12_18_DA_CAP.csv)

[Kết quả tổng hợp và mã băm nguồn](ket_qua.json). Bản Phase 2 của Minh đã được nhận tại a10c21e; lượt rà sau bàn giao xem [hồ sơ Minh](../kiem_cheo_minh/README.md) và [phiếu kiểm lại](../kiem_cheo_minh/kiem_lai/README.md).

## Minh bàn giao Phase 2, frame 18–24

Từ bản ghép Phase 1 tại `1b89f01` và dữ liệu trên `main` tại `3042003`, Minh đã nhập và xuất lại qua CVAT local (task 62). Hai tệp `nop_bai/p2/3.json` và `nop_bai/p2/goc/3.json` giống hệt nhau trước kiểm chéo. Có 9 Track và 1 Shape đơn, tổng số cuboid hiện theo frame lần lượt là 9, 8, 7, 8, 8, 7, 7.

- Frame 18 khớp 9/9 về lớp, gid và toàn bộ 16 giá trị hình học với khúc giữa. Đã đồng bộ kích thước cả đoạn, kể cả gid 2, 11, 12, 13. Gid 15 ở mép trái chỉ hiện tại frame 18 trong khúc Minh.
- Gid 2 kết thúc ở 19, Outside từ 20. Van gid 14 kết thúc ở 22, Outside từ 23.
- Giữ gid 3 cho Mercedes đỗ giữa xe gần và hatchback gid 18. Ảnh 15 và 21–24 cùng vị trí đỗ tương đối, van xanh đi qua che xe. Bản ghép thử giữ khoảng trống 16–20 và nối lại ở 21. Nhờ Văn và Vũ kiểm thêm nhận diện này.
- Gid 19 tại 19 và gid 20 tại 22, 24 lần lượt có 3, 3, 8 điểm trong hộp. Dựa vào ảnh và quỹ đạo, giữ mã với occlusion=2 và uncertain=có. Đây là ước lượng, đặc biệt ở cuối chuỗi. Cần Văn rà trực quan độc lập.

Ghép thử với `tools/ghep.py --track` cho 20 Track, 275 lượt hiện, 0 khác biệt ở frame 12 và 18. Đã đối chiếu lớp, kích thước cố định và khoảng frame của 20 gid với SO_ID.csv. Không cấp mã mới. Vũ phụ trách ghép chính thức và tự kiểm nhóm.
