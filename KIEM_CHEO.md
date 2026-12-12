# Biên bản kiểm chéo

Kết quả mới nhất: Minh đã kiểm lại bản **176 Shape tại commit 4f5c3ad**, đóng VU-QC01–08 trong phạm vi đã nêu, đủ chuyển sang ghép Phase 1. Chưa xác nhận bài nhóm đạt. Xem [báo cáo kiểm lại](ban_giao/kiem_cheo_vu/kiem_lai_176/README.md). Báo cáo 251 Shape trước sửa được giữ làm lịch sử.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 kiểm chéo VU-QC01 | Minh → Vũ | 0–12 | 59 khối Pedestrian ở phía sau | Toàn bộ hộp x<0, ngoài camera trước; còn điểm LiDAR không đủ điều kiện gán | Đã kiểm lại 4f5c3ad: đóng |
| P1 kiểm chéo VU-QC02 | Minh → Vũ | 0–12 | 13 khối xe buýt lớn | Gán Van cho xe buýt dài 7–8 m, ngoài phạm vi Van/minibus nhỏ của guideline | Đã kiểm lại 4f5c3ad: đóng |
| P1 kiểm chéo VU-QC03 | Minh → Vũ | 12 | Hai người cạnh cây bên trái | Có trong camera và đủ điểm; quanh (23.90,8.03), (23.91,8.57), khối đối chiếu có 96 và 90 điểm; chưa có nhãn tương ứng | Đã kiểm lại 4f5c3ad: đóng |
| P1 kiểm chéo VU-QC04 | Minh → Vũ | 8–12 | 5 khối xe con gần nhất bên trái | Camera cắt mép xe nhưng truncated=không | Đã kiểm lại 4f5c3ad: đóng |
| P1 rà VU-QC05 | Minh → Vũ | 0 | Van xanh tâm khoảng (41.14,3.15) | Khoảng cách tâm khoảng 41.26 m; cần đối chiếu quy ước đo theo tâm | Đã kiểm lại 4f5c3ad: đóng theo mốc gốc frame 0 đã ghi |
| P1 rà VU-QC06 | Minh → Vũ | 2–6, 8–12 | 10 khối Car quanh x31–32, y6 | Nghi đáy thấp hơn mặt đường fit 0.27–0.35 m; phép fit không thay thế kiểm tra mặt đường tại chỗ | Đã kiểm lại 4f5c3ad: đóng; dữ liệu mặt đường thưa, xem giới hạn báo cáo |
| P1 rà VU-QC07 | Minh → Vũ | 8–12 | Nhóm người gần mép phải | 7 khối cần đối chiếu vật còn trong camera hay đã ra ảnh; không kết luận chỉ từ điểm LiDAR | Đã kiểm lại 4f5c3ad: đóng |
| P1 rà VU-QC08 | Minh → Vũ | 0, 12 | Cyclist cùng người và xe | Chiều dài khối từ khoảng 1.58 lên 2.16 m, lệch khoảng 37%; cần ước lượng từ frame rõ trước Phase 2 | Đã kiểm lại 4f5c3ad: đóng |
| P1 tự rà, chưa phải kiểm chéo nhóm | Minh → Minh | 18–24 | Cụm mảnh xa gần xe buýt | Đối chiếu camera và ba hình chiếu cho thấy là cột biển báo | Đã loại khỏi bản hiện tại |
| P1 kiểm chéo phần Minh | Văn → Minh | 18–24 | Toàn khúc | Chờ Văn rà bản cá nhân; theo dõi tại [hồ sơ Minh](ban_giao/kiem_cheo_minh/README.md) và [phiếu kiểm lại](ban_giao/kiem_cheo_minh/kiem_lai/README.md) | Chưa thực hiện |
| Minh duyệt ca khó | Minh → phần Minh | 18–24 | 10 ca đã trình bày | Duyệt 1A 2B 3A 4A 5A 6A 7A 8A 9B 10A; không coi là kiểm chéo độc lập của Văn | Đã ghi QUYET_DINH.md |
| Tự rà P2 | Minh → phần Minh | 19, 22, 24 | Hai người xa | Rà vùng mở rộng còn 3 / 5 / 9 điểm; sửa đánh dấu khuất hoàn toàn và bỏ Outside tại 24 | Đã sửa bản nháp; chờ gid |
| Tự rà hiệu chỉnh | Minh → phần Minh | 12 | Hai người cạnh cây | Đủ ngưỡng, 96 và 90 điểm trong hai khối riêng | Đã thêm 2 Pedestrian vào bản hiệu chỉnh Minh |

Kết quả lịch sử trước sửa — kiểm tra cấu trúc/điểm: 251/251 khối có ít nhất 10 điểm, các giá trị hữu hạn, kích thước dương, gid Phase 1 trống. Đây không phải xác nhận chất lượng nội dung đạt. Goc của Vũ có 213 Shape, bản hiện tại 251; giữ nguyên cả hai và mã băm trong `ban_giao/kiem_cheo_vu/ket_qua.json`.

## Cập nhật sau khi Vũ sửa

Bản làm việc `nop_bai/p1/1.json` đã được xuất lại từ CVAT job #49. Có 176 Shape trên frame 0–12, mỗi Shape chứa ít nhất 11 điểm LiDAR. Bản `goc/1.json` giữ nguyên.

Ground ở các frame thân xe thưa điểm QC06 được ước lượng từ mặt đường lân cận và các frame kế tiếp. QC05 đã xử lý theo quy ước đo đến tâm từ gốc frame 0. Backup thiếu vị trí cảm biến theo frame, nên khoảng cách này phụ thuộc vào mốc làm việc. Minh đã kiểm lại bản sửa: 176/176 khối có ít nhất 11 điểm, các mục VU-QC01–08 đã đóng theo phạm vi và giới hạn ghi trong ban_giao/kiem_cheo_vu/kiem_lai_176/README.md. Chờ bài Văn và kiểm nối để ghép nhóm.

## Bổ sung khúc 12–18

Tự kiểm 63 Shape do Vũ bàn giao với hỗ trợ AI, đủ frame 12–18. Mỗi Shape chứa ít nhất 11 điểm LiDAR. Hai frame gối lấy từ các tệp Phase 1 của Vũ và Minh. Kết quả so khớp ở hai mốc chỉ kiểm tra tính nhất quán của file ghép.

Rà lại các ca khó ở frame 17 gồm một xe đỗ xa và hai người phía xa. Hai cụm người sát lề trái ở frame 16–17 có dưới 10 điểm trong vùng thử và được để ngoài bản ghép. Việc kiểm chéo độc lập khúc 12–18 và quy ước đo khoảng cách theo vị trí cảm biến vẫn cần xác nhận.

## Rà kỹ thuật khúc 12–24

Vũ nhờ trợ lý AI kiểm tra trên bản `bedf2ee`, đối chiếu ảnh camera và đếm điểm trong cuboid. Khúc 12–18 có 63 Shape, ít nhất 11 điểm mỗi khối. Khúc 18–24 có 50 Shape, ít nhất 13 điểm mỗi khối. Cả hai khúc đạt các kiểm tra cấu trúc và thuộc tính Phase 1. Các Shape gối ở frame 12 (12 khối) và 18 (8 khối) khớp tọa độ và thuộc tính do dùng mốc chung. Việc Văn kiểm độc lập phần Minh sẽ ghi khi Văn thực hiện.

| Mã | Frame | Phát hiện và bằng chứng | Trạng thái |
|---|---:|---|---|
| P1-QC18 | 18 | Nghi thiếu người đi bộ bị che, sát mép trái. Ảnh còn thấy đầu và vai, vùng ứng viên quanh (24,98; 8,68; 1,24) m có 32 điểm. So quỹ đạo từ frame 17, nếu khớp thì bổ sung ở cả hai bản làm việc tại frame gối và rà occlusion, truncated. | Vũ bổ sung với hỗ trợ AI vào hai bản làm việc. Khối có 32 điểm, đánh dấu che khuất và cắt mép |
| P1-QC24 | 24 | Nghi thiếu người xa phía trong vỉa hè. Ảnh còn thấy người tại vùng nối tiếp từ frame 23. Hộp thử quanh (47,39; -4,75; 1,50) m có 42 điểm, trong khi hộp thử phía ngoài chỉ có 9 điểm. Rà ba hình chiếu và ngưỡng 40 m trước khi chốt. | Đã đối chiếu lại: bản Minh đã có đúng người phía trong tại (47,36; -4,86), 45 điểm. Giữ Shape này |
| P1-QC17 | 17 | Xe đỗ xa ở khoảng (39,46; 6,29) m có 11 điểm. Hai người xa ở khoảng (49,26; -5,47) và (49,34; -6,40) m có 26 điểm mỗi hộp. Cần kiểm lại sự tương ứng giữa ảnh và cụm điểm, cùng phạm vi gán. | Cần đối chiếu |
| P1-QC19–22 | 19, 22 | Kiểm thử các hộp ước tính cho người xa bị gián đoạn tại (48,68; -5,30) và (48,03; -6,20) m, lần lượt có 3 và 4 điểm. | Giữ trạng thái cần rà tracking |

## Chốt sửa khúc 12–24

Sau lượt rà, Vũ bổ sung với hỗ trợ AI một Pedestrian tại frame 18 vào hai bản làm việc. Khối chứa 32 điểm LiDAR. Ở frame 24, người phía trong đã có Shape với 45 điểm LiDAR, nên giữ bản hiện có. Các bản gốc trong goc giữ nguyên. Vị trí xe ghi hình theo frame chưa có trong backup, nên kiểm tra khoảng cách ở ca người xa dựa trên đối chiếu ảnh và đặc điểm cảnh, không phải phép đo có pose chuẩn.

Bản Phase 1 ghép lại có 270 Shape trong 25 frame. Công cụ ghép không báo khác biệt ở frame 12 và 18. Các ghi chú tại frame 17 được giữ để Minh đối chiếu trong Phase 2.

## Tự kiểm tracking 0–18

Vũ và trợ lý AI thực hiện tracking cho hai khúc đầu trên bản Phase 1 đã chốt. Bản 0–12 có 17 Track. Bản 12–18 có 13 Track và 2 Shape một frame. Đã kiểm tính duy nhất của gid trong từng frame, kích thước cố định theo Track và dữ liệu xuất lại từ CVAT. Ở frame 12, 12 vật trùng lớp, gid và hình học. Frame 18 có 9 vật chờ Minh đối chiếu với khúc cuối.

Xem [biên bản rà nối Phase 2](ban_giao/kiem_cheo_phase2/README.md) và [bảng từng vật](ban_giao/kiem_cheo_phase2/chi_tiet_frame_goi.csv). Đối chiếu sơ bộ với bản nháp Minh cho thấy 8 cặp tại frame 18, thiếu người sát mép trái mang gid 15 và có 4 cặp lệch kích thước trên 15%.

## Minh bàn giao Phase 2, frame 18–24

Từ bản ghép Phase 1 tại `1b89f01` và dữ liệu trên `main` tại `3042003`, Minh đã nhập và xuất lại qua CVAT local (task 62). Hai tệp `nop_bai/p2/3.json` và `nop_bai/p2/goc/3.json` giống hệt nhau trước kiểm chéo. Có 9 Track và 1 Shape đơn, tổng số cuboid hiện theo frame lần lượt là 9, 8, 7, 8, 8, 7, 7.

- Frame 18 khớp 9/9 về lớp, gid và toàn bộ 16 giá trị hình học với khúc giữa. Đã đồng bộ kích thước cả đoạn, kể cả gid 2, 11, 12, 13. Gid 15 ở mép trái chỉ hiện tại frame 18 trong khúc Minh.
- Gid 2 kết thúc ở 19, Outside từ 20. Van gid 14 kết thúc ở 22, Outside từ 23.
- Giữ gid 3 cho Mercedes đỗ giữa xe gần và hatchback gid 18. Ảnh 15 và 21–24 cùng vị trí đỗ tương đối, van xanh đi qua che xe. Bản ghép thử giữ khoảng trống 16–20 và nối lại ở 21. Nhờ Văn và Vũ kiểm thêm nhận diện này.
- Gid 19 tại 19 và gid 20 tại 22, 24 lần lượt có 3, 3, 8 điểm trong hộp. Dựa vào ảnh và quỹ đạo, giữ mã với occlusion=2 và uncertain=có. Đây là ước lượng, đặc biệt ở cuối chuỗi. Cần Văn rà trực quan độc lập.

Ghép thử với `tools/ghep.py --track` cho 20 Track, 275 lượt hiện, 0 khác biệt ở frame 12 và 18. Đã đối chiếu lớp, kích thước cố định và khoảng frame của 20 gid với SO_ID.csv. Không cấp mã mới. Vũ phụ trách ghép chính thức và tự kiểm nhóm.

## Minh phản hồi VAN-MINH-08–10 theo tin bàn giao của Văn

Đối chiếu bản `a10c21e` qua backup xuất lại từ CVAT local (task 63), ảnh camera và PCD đề. [Số điểm từng frame](ban_giao/kiem_cheo_minh/minh_08_10.csv) đếm trong hộp xoay XYZ, không nới biên. Dòng `de_xuat` chỉ có trong bản thử (task 64).

- **08 · Mercedes gid 3.** Hai khúc đã cùng kích thước 3,79252 × 1,73553 × 1,56695 m. Chênh 16,07% tương ứng chiều cao nháp 1,35 m. Còn mở phần trạng thái. Bản hiện tại Outside từ 16 và hiện lại ở 21. Ảnh cho thấy van đi qua vị trí xe đỗ. Khi nội suy XY và hướng giữa 15 và 21, lấy đáy theo xe đỗ cùng lề, hộp thử chứa 29 điểm ở 16 và 0 điểm ở 17–20. Nội suy tuyến tính cả Z cho 26 điểm ở 16. Đây là ước lượng, 0 điểm trong hộp thử chưa tự chứng minh che hoàn toàn. Đề xuất giữ xe ở 16, bật Occluded 17–20, tắt ở 21. Gói của Vũ đã áp dụng phía khúc Văn trong `nop_bai/p2/2.json` tại 16–18. Gói không kèm `nop_bai/p2/3.json` đã nối; bản Minh trên nhánh hiện tại vẫn bắt đầu gid 3 ở 21. Vì vậy frame 18 đang có 10 vật phía Văn và 9 phía Minh, cần đồng bộ bản Minh trước khi ghép chính thức. Lượt rà có hỗ trợ Codex, chờ Văn xác nhận độc lập.
- **09 · Gid 19.** Frame 18–20 có 25, 3, 13 điểm. Frame 19 dưới ngưỡng, có quan sát hai phía.
- **10 · Gid 20.** Frame 21–24 có 22, 3, 32, 8 điểm. Frame 22 và 24 dưới ngưỡng. Frame 24 cuối chuỗi nên không có quan sát phía sau để xác nhận.

Theo GUIDELINE mục 1, 3, 4, uncertain không thay thế ngưỡng 10 điểm. Ba trường hợp 3/3/8 điểm không đủ căn cứ bật Occluded cho che hoàn toàn. Bản hiện tại giữ các lựa chọn 3A, 4A của Minh. Đề nghị nhóm thống nhất có loại các lượt dưới ngưỡng khỏi phần hiện của Track và giữ cùng gid khi hiện lại hay không. Nếu loại frame 24 của gid 20, cập nhật mốc cuối thành 23 trong SO_ID.csv. Chưa đóng các mục này.

### Thử đồng bộ Mercedes trước khi ghép

Từ gốc repo tại mốc dữ liệu trên, chạy với thư mục đầu ra mới. Bản thử chỉ thay gid 3, không ghi vào nop_bai hoặc goc.

```powershell
python ban_giao/kiem_cheo_minh/thu_gid3.py "$env:TEMP/thu_gid3"
python tools/ghep.py nop_bai/p2/1.json "$env:TEMP/thu_gid3/2.json" "$env:TEMP/thu_gid3/3.json" --track --goc cvat/d26_nhom_backup.zip --ra "$env:TEMP/thu_gid3/nhom.zip" --bao-cao "$env:TEMP/thu_gid3/kiem.csv"
```

Bản thử do Vũ chuẩn bị được báo cáo có 20 Track, 280 lượt Track-frame và 0 sai khác. Kết quả đó cần phân biệt với trạng thái nhánh sau khi nhận gói: chỉ bản khúc Văn đã cập nhật, bản Minh chưa được đồng bộ; chưa có `nop_bai/p2/nhom.json` hoặc phiếu ghép mới trong gói. Xem [checklist phần còn lại của Văn](ban_giao/VIEC_CON_LAI_VAN.md). Các frame gid 19/20 có 3/3/8 điểm vẫn dưới ngưỡng 10, chờ quyết định nhóm.
