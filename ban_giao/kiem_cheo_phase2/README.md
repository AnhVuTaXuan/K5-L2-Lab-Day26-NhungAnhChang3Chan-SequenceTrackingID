# Biên bản kiểm tra nối Phase 2

Theo phân công, Vũ phụ trách khúc 0–12, Văn phụ trách khúc 12–18 và Minh phụ trách khúc 18–24. Nguồn đối chiếu gồm hai bản Phase 2 ở commit `0c71676` và bản tracking nháp `3_p2_nhap_chua_gid.json` của Minh. Phạm vi, người rà và nguồn dữ liệu được ghi tại [biên bản chung](../../KIEM_CHEO.md).

| Phạm vi theo phân công | Đã kiểm | Kết quả |
|---|---|---|
| Khúc 0–12 | 17 Track, gid trong từng frame, kích thước trên keyframe nhìn thấy | Gid hợp lệ và không trùng trong một frame. Kích thước cố định theo từng Track. |
| Khúc 12–18 | 13 Track và 2 Shape một frame, gid trong từng frame, kích thước trên keyframe nhìn thấy | Gid hợp lệ và không trùng trong một frame. Kích thước cố định theo từng Track. |
| Frame 12 | 12 vật của Vũ và 12 vật của khúc giữa | Cả 12 cặp khớp lớp, gid và hình học. |
| Frame 18 | 9 vật bàn giao và 8 vật trong bản nháp của Minh | 8 cặp khớp lớp, tâm và hướng. Cả 8 cặp chờ điền gid ở bản nháp Minh. Thiếu người ở mép trái tương ứng gid 15. |

## Việc cần xử lý khi nhận bản Phase 2 của Minh

- Bổ sung hoặc đối chiếu lại người sát mép trái ở frame 18, gid 15, gần tâm XY (24,98; 8,68) m trong bản Phase 1 đã chốt.
- So và thống nhất kích thước ở bốn cặp có chênh lệch trên 15%. Gid 2 lệch 17,34%, gid 11 lệch 46,16%, gid 12 lệch 21,43% và gid 13 lệch 16,07%. Tỷ lệ là chênh lệch lớn nhất trên ba trục kích thước so với cạnh ngắn hơn của mỗi cặp. Đây là kết quả so với bản nháp của Minh.
- Khi có bản `nop_bai/p2/3.json`, kiểm lại lớp, gid, kích thước và hướng ở frame 18 bằng bản mới. Rà trạng thái ra khỏi vùng hoặc che khuất của các vật gián đoạn trước khi chốt.

[Bảng đối chiếu từng vật ở frame 12 và 18](chi_tiet_frame_goi.csv) · [Bảng gid đã cấp](../DOI_CHIEU_GID_12_18_DA_CAP.csv)

[Kết quả tổng hợp và mã băm nguồn](ket_qua.json). Nhóm sẽ ghi lượt kiểm lại tại đây khi có bản Phase 2 mới của Minh.
