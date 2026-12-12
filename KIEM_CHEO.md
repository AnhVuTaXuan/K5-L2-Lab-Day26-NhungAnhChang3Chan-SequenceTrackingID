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
| P1-QC24 | 24 | Người phía trong vỉa hè có tâm gần (47,36; -4,86) m, khoảng 47,6 m từ gốc. Có 45 điểm nhưng vượt giới hạn 40 m. | Đã bỏ khỏi bản làm việc Phase 1; goc/ giữ nguyên |
| P1-QC17 | 17 | Hai người xa có tâm ở khoảng (49,26; -5,47) và (49,34; -6,40) m, vượt giới hạn 40 m. | Đã bỏ khỏi bản làm việc Phase 1; goc/ giữ nguyên |
| P1-QC19–22 | 19, 22 | Tâm hai người ở khoảng 49,0 m và 48,4 m, vượt giới hạn 40 m; các hộp thử có ít điểm. | Đã bỏ các khối người xa khỏi bản làm việc Phase 1/2 và SO_ID; goc/ giữ nguyên |

## Chốt sửa khúc 12–24

Sau lượt rà, Vũ bổ sung với hỗ trợ AI một Pedestrian tại frame 18 vào hai bản làm việc; khối chứa 32 điểm LiDAR. Rà phạm vi sau đó xác định các Pedestrian gid 19/20 nằm ngoài 40 m; 24 Shape có tâm ngoài 40 m (15 Pedestrian xa, một Van frame 1 và Car gid 18 frames 18–24) đã bị loại khỏi các bản Phase 1 làm việc; goc/ giữ nguyên.

Bản Phase 1 làm việc sau rà phạm vi có 249 Shape trong 25 frame. Công cụ ghép không báo khác biệt tại frame nối. Đã áp dụng ngưỡng tâm 40 m nhất quán cho cả ba khúc; goc/ giữ nguyên.

## Tự kiểm tracking 0–18

Vũ và trợ lý AI thực hiện tracking cho hai khúc đầu trên bản Phase 1 đã chốt. Bản 0–12 có 17 Track. Bản 12–18 hiện có 10 Track và 2 Shape một frame sau lọc phạm vi. Đã kiểm tính duy nhất của gid trong từng frame, kích thước cố định theo Track và dữ liệu xuất lại từ CVAT. Ở frame 12, 12 vật trùng lớp, gid và hình học. Frame 18 hiện khớp 7 vật trong phạm vi giữa hai khúc.

Xem [biên bản rà nối Phase 2](ban_giao/kiem_cheo_phase2/README.md) và [bảng từng vật](ban_giao/kiem_cheo_phase2/chi_tiet_frame_goi.csv). Đối chiếu sơ bộ với bản nháp Minh cho thấy 8 cặp tại frame 18, thiếu người sát mép trái mang gid 15 và có 4 cặp lệch kích thước trên 15%.

## Kiểm chéo Phase 2 sau bàn giao Minh

Rà kỹ thuật có hỗ trợ Codex. Văn đã push phần khúc 12–18; lượt kiểm chéo độc lập trực tiếp của Văn vẫn chưa được xác nhận.

- Mercedes gid 3 được nối qua frames 16–20 ở hai tệp làm việc; kích thước giữ ổn định, bật Occluded frames 17–20. Bản gốc goc/ giữ nguyên.
- Gid 19/20 và Car gid 18 đều có tâm ngoài 40 m; đã loại các Track khỏi Phase 2 làm việc/SO_ID. Van gid 14 ở frame 1 có tâm 40,24 m nên frame này cũng đã bỏ; Track bắt đầu ở frame 2.
- Ghép lại còn 17 Track (gid 1–17), 256 lượt Track-frame hoạt động, 269 shape record gồm Outside; frame 12 khớp 12/12, frame 18 khớp 7/7, CSV biên có 0 khác biệt.
- Car gid 3 frame 7 (9 điểm) và Pedestrian gid 17 frame 9 (3 điểm) là hai frame thưa điểm; đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và liên kết Track, không gán thuộc tính occlusion vì dưới 10 điểm. Ngoài hai frame thưa điểm nêu trên, keyframe P2 còn lại không bị đánh dấu Occluded có ít nhất 12 điểm; P1 thấp nhất 11 điểm.
- Các shape có tâm ngoài 40 m đã được loại khỏi bản làm việc: 24 Shape Phase 1 và các keyframe tương ứng trong P2; goc/ giữ nguyên. gid 14 bắt đầu ở frame 2; gid 18/19/20 không còn trong SO_ID.

Kết quả rà riêng hai keyframe thưa điểm (9 và 3 điểm) được ghi tại [rà kỹ thuật keyframe thưa](ban_giao/kiem_cheo_phase2/RA_SOAT_KY_THUAT_KEYFRAME_THUA.md). Đây là rà kỹ thuật có hỗ trợ Codex, không phải xác nhận trực tiếp của Văn; chưa nghiệm thu ngưỡng 10 điểm.

Bằng chứng chi tiết ở ban_giao/kiem_cheo_phase2/README.md, ban_giao/kiem_cheo_phase2/RA_SOAT_KY_THUAT_KEYFRAME_THUA.md, ban_giao/kiem_cheo_minh/README.md và ban_giao/kiem_cheo_minh/kiem_lai/README.md. Hai keyframe thưa điểm chưa được nghiệm thu theo ngưỡng 10 điểm; Văn chưa có xác nhận kiểm độc lập trực tiếp trong repo.

## Trạng thái nộp có ghi nhận giới hạn — 13/12/2026

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.

- Car gid 3/frame 7: 9 điểm; Pedestrian gid 17/frame 9: 3 điểm. Đã tắt Occluded tại commit `1c491ac`, giữ uncertain=có và cùng Track/gid; không nới hộp để đạt số điểm. Đây là trạng thái ước lượng Phase 2 được nhóm quyết định giữ; không phải Shape quan sát đạt ngưỡng 10 điểm.
- Rà kỹ thuật Phase 1 Minh: 33/33 Shape có 32–14046 điểm, tâm XY trong 20,51377–31,80267 m; frame nối 18 khớp 6/6 Shape. Bằng chứng: `ban_giao/kiem_cheo_minh/kiem_lai/RA_KY_THUAT_20261213.md` và CSV đi kèm.
- Kiểm tra tự động không thay thế kiểm chéo trực quan về lớp, độ khít, đáy, hướng và camera visibility. Phần kiểm chéo trực quan độc lập chưa có xác nhận; không đánh dấu hoàn tất C5.
- Hồ sơ ghi đầy đủ hạn chế để Coach đánh giá. Chưa có mức trừ điểm cố định cho hai ca này trong rubric.
- Mỗi thành viên tự nộp link repo trên LMS. Chưa có bằng chứng xác nhận đã nộp LMS. Email cá nhân chưa cung cấp, theo yêu cầu để bổ sung sau của Vũ.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
