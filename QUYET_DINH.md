# Sổ quyết định

Đinh Hữu Minh duyệt ngày 12/12/2026 theo thứ tự: **1A, 2B, 3A, 4A, 5A, 6A, 7A, 8A, 9B, 10A**. Đây là quyết định cho phần Minh; chưa thay thế bàn giao gid hoặc đồng thuận cả nhóm. Bản sổ của Văn chưa được bàn giao.

| Ca | Frame | Lựa chọn | Quyết định và áp dụng | Trạng thái |
|---|---|---|---|---|
| 1 | 18–23 | A | Van xanh: giữ lớp Van và nhận diện; truncated ở 20–22; Outside tại 23 | Minh đã duyệt, đã áp dụng |
| 2 | 18–20 | B | Xe con đen sát trái: theo xác nhận của Minh, đã khỏi vùng gán; Outside tại 20 | Minh đã duyệt, đã áp dụng |
| 3 | 19 | A | Giữ liên kết người xa; rà vùng thân mở rộng còn 3 điểm. Không thêm Shape P1; Track nháp dùng occlusion=2, uncertain=có, không ghi Occluded hoàn toàn | Đã rà và sửa nháp; chờ đối chiếu gid |
| 4 | 22, 24 | A | Giữ liên kết người xa; rà mở rộng còn 5 điểm ở 22 và 9 ở 24. Bỏ Outside tại 24, không ghi Occluded hoàn toàn; dùng occlusion=2, uncertain=có | Đã rà và sửa nháp; chờ đối chiếu gid |
| 5 | 21–24 | A | Mercedes là Car, giữ kích thước; ưu tiên gid Văn đã cấp, chưa tự cấp gid mới | Minh đã duyệt, chờ bàn giao |
| 6 | 18–24 | A | Hatchback là Car, Track riêng với Mercedes; giữ nhận diện và kích thước | Minh đã duyệt, đã áp dụng ở nháp |
| 7 | 18–24 | A | Ba người gần nhau là ba Pedestrian/Track riêng; nối theo trang phục và quỹ đạo | Minh đã duyệt, đã áp dụng ở nháp |
| 8 | 18–24 | A | Không gán cột biển báo, xe buýt lớn ngoài năm lớp và xe đạp dựng không người | Minh đã duyệt, đã áp dụng |
| 9 | 0 | B | Đo ngang từ gốc tọa độ frame 0 đến tâm Van (41,1413; 3,1504) m được 41,26 m. Mép gần nhất 38,77 m. Dùng giá trị theo tâm để xử lý VU-QC05 | Minh đã chọn cách đo theo tâm. Vũ áp dụng cho frame 0 và bỏ Shape trong bản làm việc. Backup thiếu vị trí cảm biến theo frame |
| 10 | 12 | A | Giữ một Cyclist cho người và xe. Hai người cạnh cây có 96 và 90 điểm trong các khối đề xuất; bổ sung hai Pedestrian | Minh đã duyệt, đã kiểm tra và bổ sung |

Các frame dưới ngưỡng điểm ở ca 3–4 vẫn là trạng thái ước lượng trong Track nháp, không được dùng để tuyên bố có Shape quan sát đủ điểm. Khi ghép với nhóm cần kiểm tra lại cùng gid và quy ước cho đoạn thưa điểm.

Bằng chứng kiểm tra và lựa chọn: `ban_giao/duyet_10_ca_minh.json`.

## Rà lại phạm vi 40 m sau khi ghép Phase 2

Theo quy ước đo ngang từ gốc đến tâm và ngưỡng tối đa 40 m, đã loại 24 shape records ngoài vùng khỏi bản Phase 1 làm việc; gid 19/20 và Car gid 18 khỏi Phase 2; Van gid 14 bắt đầu ở frame 2. Bản gốc trong goc/ không đổi.

## Sửa cờ hai frame thưa điểm — 13/12/2026

Codex thực hiện theo yêu cầu Vũ: tắt Occluded tại gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) trong P2/1 và bản ghép. Không có bằng chứng che hoàn toàn 0 điểm để dùng cờ này. Giữ một Track/gid, hình học và uncertain=có; không gán occlusion=0/1/2 vì guideline giới hạn thuộc tính đó cho vật còn ít nhất 10 điểm. Cách giữ hai trạng thái ước lượng đã được nhóm chốt theo phần mở đầu GUIDELINE.md; không xác nhận chúng đạt ngưỡng 10 điểm. Bản gốc giữ nguyên.

## Quyết định chốt bản nộp của Vũ — 13/12/2026

Sau khi mở task P2 0–12 trên CVAT và xác nhận hai đối tượng có ít điểm, Vũ yêu cầu giữ nguyên Car gid 3/frame 7 (9 điểm) và Pedestrian gid 17/frame 9 (3 điểm), ghi rõ trong báo cáo và chốt bản nộp hiện tại. Giữ hình học, cùng Track/gid, uncertain=có và Occluded=false theo bản repo; không thay đổi annotation trong lần chốt này. Số điểm là kết quả đo PCD đã lưu, không phải số đếm mới trên CVAT.

Hai frame vẫn dưới ngưỡng 10 điểm. Cách biểu diễn Phase 2 đã được nhóm chốt theo GUIDELINE.md; không còn mục chờ Coach duyệt riêng. Kiểm chéo trực quan độc lập vẫn có giới hạn như đã công bố.

## Chốt quy ước hai frame thưa điểm

Theo phần mở đầu GUIDELINE.md, ca chưa quy định được nhóm chốt và ghi vào QUYET_DINH.md. Nhóm chốt theo quyết định của Vũ: giữ gid 3/frame 7 (9 điểm) và gid 17/frame 9 (3 điểm) dưới dạng trạng thái ước lượng Phase 2 trong cùng Track/gid; uncertain=có, Occluded=false. Không thêm Shape Phase 1 tại hai vị trí dưới ngưỡng. Quyết định này không cần chờ Coach duyệt riêng; không tuyên bố hai frame có đủ 10 điểm và không thay thế kiểm chéo trực quan.
