# Minh kiểm chéo Phase 1 của Vũ — frame 0–12

**Lịch sử bản 251 Shape.** Vũ đã sửa thành 176 Shape tại 4f5c3ad; xem [kết quả kiểm lại mới nhất](KIEM_LAI_VU_176.md).

Ngày rà: 12/12/2026. Người kiểm: Đinh Hữu Minh; chủ khúc: Tạ Xuân Anh Vũ.

## Kết luận

**Chưa đạt kiểm chéo nội dung, chờ Vũ xử lý.** Bản hiện tại có 251 Shape, đủ 13 frame, không có Track; 251/251 khối có ít nhất 10 điểm bên trong (nhỏ nhất 11, lớn nhất 1701). Điều này chỉ xác nhận có điểm trong khối, không chứng minh vật thuộc phạm vi camera, đúng lớp hoặc ôm sát.

Ba nhóm lỗi trên các khối hiện có gồm 59 khối sau camera, 13 khối xe buýt gán Van và 5 khối thiếu truncated. Đây là **77 lượt khối theo frame**, không phải 77 vật khác nhau. Ngoài ra xác nhận thiếu hai người ở frame 12. Các nghi vấn khoảng cách, đáy khối, kích thước và vùng nhìn được tách riêng là cần đối chiếu, không ghi thành lỗi chắc chắn.

## Phát hiện và việc Vũ cần làm

| Mã | Frame | Bằng chứng | Đề nghị | Trạng thái |
|---|---|---|---|---|
| VU-QC01 | 0–12 | 59 Pedestrian có toàn bộ hộp x<0, phía sau camera trước nhìn dọc +X. Ví dụ F0 vật #1 tâm (-17.146,-4.247), #4 (-6.50,-4.65); F12 #10–13 đều x âm | Bỏ các khối không xuất hiện trong camera trước; rà lại phạm vi gán toàn đoạn | Lỗi xác nhận, chờ Vũ sửa |
| VU-QC02 | 0–12 | 13 khối Van tương ứng xe buýt lớn giữa đường, chiều dài 7.03–8.02 m; ví dụ F0 #13, F6 #6, F12 #14 | Không gán xe buýt lớn thành Van hoặc Truck; loại theo phạm vi năm lớp | Lỗi xác nhận, chờ Vũ sửa |
| VU-QC03 | 12 | Hai người cạnh cây bên trái có trong camera và các cụm điểm riêng quanh (23.90,8.03), (23.91,8.57); khối đối chiếu chứa 96 và 90 điểm. Bản Vũ không có Pedestrian tại các vị trí này | Bổ sung hai Pedestrian sau khi tự rà ba hình chiếu; tham khảo hieu_chinh/3.json, không cần sao chép nguyên kích thước | Lỗi xác nhận, chờ Vũ sửa |
| VU-QC04 | 8–12 | Xe con gần nhất bên trái bị cắt mép ảnh, nhưng cả năm Shape để truncated=không; F8 #17, F9 #11, F10 #3, F11 #15, F12 #18 | Đổi truncated=có, giữ kích thước thật | Lỗi xác nhận, chờ Vũ sửa |
| VU-QC05 | 0 | Van xanh #2 tâm (41.141,3.150), khoảng cách tâm XY từ gốc frame 0 khoảng 41.26 m | Đối chiếu quy ước đo theo tâm. Minh đã duyệt quy ước này cho phần mình, chưa đại diện đồng thuận nhóm | Cần đối chiếu |
| VU-QC06 | 2–6, 8–12 | Car quanh x31–32, y6 có đáy thấp hơn mặt đường fit từ các điểm mặt đường khoảng 0.27–0.35 m; ví dụ F6 #5 và F12 #15. Khối ít điểm và kích thước cao cần soi lại | Rà Side/Front và mặt đường tại chỗ; không tự nâng khối chỉ theo mặt phẳng fit | Cần đối chiếu hình học |
| VU-QC07 | 8–12 | Nhóm người gần bên phải dần rời ảnh; nhiều hộp vẫn còn trong LiDAR. Việc còn điểm không đủ chứng minh còn thấy trong camera | Vũ đối chiếu từng người và từng frame với mép phải, loại vật không còn trong ảnh và điền truncated nếu còn thấy một phần | Cần đối chiếu camera |
| VU-QC08 | 0 và 12 | Cyclist cùng người và xe có chiều dài 1.575 m ở F0 và 2.158 m ở F12, lệch khoảng 37.0%; hướng nhìn chung theo -X phù hợp chuyển động | Ước lượng kích thước thật từ frame rõ, tránh co theo phần điểm; chuẩn hóa trước Phase 2 | Cần đối chiếu kích thước |

`#` là thứ tự Shape trong riêng frame ở JSON đã rà, tính từ 1, **không phải ID giao diện CVAT hoặc gid**. CSV kèm thêm chỉ số Shape toàn tệp và tâm XY để tìm đúng vật sau khi nhập lại.

## Cách kiểm và giới hạn

- Đã đọc ảnh camera cả 13 frame 0–12; đếm điểm cho toàn bộ 251 khối bằng phép đổi tọa độ về hệ riêng của cuboid, có tính đủ ba góc quay Euler XYZ.
- Kiểm tra cấu trúc JSON, frame, lớp, kích thước dương, hữu hạn, 16 giá trị points và bộ thuộc tính. gid Phase 1 đều trống, không có Track.
- Đã soi riêng Top/Side/Front cho các mẫu F0 #11/#13/#16, F6 #5, F12 #15/#16 và đối chiếu thêm hai người thiếu ở frame 12. Không tuyên bố đã soi thủ công ba hình chiếu cho cả 251 khối.
- Không có hiệu chuẩn camera trong backup để chiếu chính xác mọi hộp sang ảnh; ngoài các hộp hoàn toàn phía sau, các ca mép vùng nhìn được giữ ở mức cần đối chiếu.
- Mặt đường fit chỉ dùng phát hiện nghi vấn, không phải mặt đất chuẩn tại từng vật; kích thước tham khảo không phải ground truth.
- Bản gốc của Vũ có 213 Shape, bản hiện tại 251 Shape. Hai bản khác nhau được ghi nhận, không coi đó tự thân là lỗi; không ghi đè bản gốc.
- Chỉ rà Phase 1. Chưa có Phase 2/gid để kết luận tracking hoặc chỗ nối 12 với Văn.
- Không sửa bất kỳ nhãn nào của Vũ. Chủ khúc tự sửa bản hiện tại, giữ nguyên goc/, rồi gửi kiểm lại.

## Bằng chứng bàn giao

- [Danh sách 251 khối và số điểm](kiem_cheo_vu/chi_tiet_251_cuboid.csv)
- [Từng phát hiện, tọa độ và trạng thái](kiem_cheo_vu/phat_hien.csv)
- [Mã băm nguồn, phạm vi và thống kê](kiem_cheo_vu/ket_qua.json)
- Ảnh và point cloud dùng trực tiếp từ backup đề; không đưa các bản giải nén hoặc ảnh cắt lên repo.
