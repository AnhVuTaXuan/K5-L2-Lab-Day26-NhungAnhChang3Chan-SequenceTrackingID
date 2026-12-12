# Phần Văn cần hoàn tất và bàn giao

Ngày 12/12/2026. Nguồn nội dung: gói `GOI_VAN_DE_PUSH` do Vũ chuẩn bị; 19/19 tệp khớp SHA256SUMS khi nhận. Đã đối chiếu với nhánh `origin/van` tại `38bd7ee`. README trong gói là tài liệu bàn giao; thao tác nhận và push thực hiện theo yêu cầu của Văn.

## Đã nhận

- Phase 1 khúc 12–18: 64 Shape; goc 63 Shape. Hai tệp đã giống bản trên repo, không sửa Phase 1.
- Phase 2 khúc 12–18: 13 Track và 2 Shape một frame. Nhận bản Vũ chuẩn bị, có cầu nối Mercedes gid 3 ở frame 16–18; goc giữ nguyên.
- SO_ID.csv, hồ sơ kiểm chéo khúc Văn và bảng điểm Minh đã có trên repo, giống gói.
- Báo cáo Văn đã nhận từ gói. Chỉ chỉnh mô tả trạng thái ghép để khớp các tệp thực có; không ghi nhận Văn đã kiểm trực quan độc lập.

## Văn cần làm thêm

- [ ] Xác nhận trực tiếp trên CVAT nhận diện Mercedes gid 3 và trạng thái tại đoạn 16–21; ghi ngày, người kiểm, nguồn và kết luận vào `KIEM_CHEO.md`.
- [ ] Rà gid 19 tại frame 19 (3 điểm), gid 20 tại frame 22 (3 điểm) và 24 (8 điểm). Ghi quyết định đã thống nhất vào `QUYET_DINH.md`; uncertain không thay cho ngưỡng điểm.
- [ ] Xác nhận kiểm chéo độc lập Phase 1 khúc Minh 18–24; hiện hồ sơ chưa có lượt Văn xác nhận.
- [ ] Rà lại báo cáo cá nhân sau khi có kết quả, rồi tự nộp link repo trên LMS theo yêu cầu bài.

## Cần Vũ/Minh đồng bộ trước khi ghép cuối

- [ ] Gửi bản `nop_bai/p2/3.json` đã nối gid 3 tại 18–20. Gói này không kèm bản đó. Không sửa `goc/3.json`.
- [ ] Ghép lại bằng `tools/ghep.py --track`, kiểm biên 12/18, cập nhật hồ sơ ghép và tạo `nop_bai/p2/nhom.json`.
- [ ] Chạy tự kiểm Phase 2 sau khi đủ dữ liệu và báo cáo cả nhóm.

## Chênh lệch đã phát hiện khi nhận gói

Gói mô tả bản thử có 280 lượt Track-frame và frame 18 khớp 10/10, nhưng chỉ kèm bản khúc Văn đã sửa. Bản Minh trên nhánh nhận vẫn bắt đầu Mercedes ở frame 21, nên frame 18 hiện có 10 vật phía Văn và 9 phía Minh. Không tự tạo nhãn phía Minh để thay cho bản Vũ/Minh đã chuẩn bị. `BAN_GIAO_MINH.md` giữ bản mới trên repo; không ghi đè bằng mô tả local trong gói. Các kết quả 280/10–10 được ghi rõ là kết quả bản thử, chưa phải nghiệm thu nhánh nhận.

Phần rà kỹ thuật local cũ trước khi nhận gói được giữ trong git stash có tên `Backup local audit before importing Vu handover for van`; không đưa các kết luận cũ vào hồ sơ mới.


## Cập nhật nhận gói riêng phần Văn — 13/12/2026

Đã nhận `GOI_VAN_CHI_PUSH_PHAN_VAN`: P1/2 hiện 59 Shape; P2/2 hiện 10 Track và 2 Shape. Bản gốc giữ nguyên. Nhận các tệp có sẵn do Vũ chuẩn bị, không tự tạo/sửa nhãn. Báo cáo 7/7 là kết quả bản local Vũ khi đồng bộ cả nhóm, chưa phải kết quả nhánh nhận.

Gói này không chứa phần Vũ/Minh, SO_ID hoặc nhom.json; nhóm cần đồng bộ bộ dữ liệu sau lọc 40 m và sổ 17 gid trước khi ghép cuối. Gid 18/19/20 đã được loại khỏi khúc Văn trong bản mới; ghi chú trước đây về kiểm các gid đó là lịch sử của phiên bản cũ. Việc xác nhận kiểm chéo độc lập và ghi quyết định chính thức của Văn vẫn còn chờ.
