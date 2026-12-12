# Team

## Thông tin nhóm

- Tên nhóm: Những Anh Chàng 3 Chân
- Lớp / Level: K5 / L2
- Repo nhóm: [K5-L2-Lab-Day26-NhungAnhChang3Chan-SequenceTrackingID](https://github.com/AnhVuTaXuan/K5-L2-Lab-Day26-NhungAnhChang3Chan-SequenceTrackingID)

## Thành viên

STT là tên tệp JSON cá nhân ở cả hai phase. Hai khúc liền nhau cùng gán frame gối. Email sẽ được bổ sung sau.

| STT | Họ tên | MSSV | Email | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ----- | ------------ | ------- |
| 1 | Tạ Xuân Anh Vũ | 2A202603173 | | 0–12 | Trưởng nhóm, giữ biên bản kiểm chéo, ghép và tự kiểm hai phase, tổng hợp báo cáo nhóm |
| 2 | Trần Anh Văn | 2A202603058 | | 12–18 | Giữ sổ quyết định, kiểm chéo khúc của Minh |
| 3 | Đinh Hữu Minh | 2A202603129 | | 18–24 | Giữ sổ ID, kiểm chéo khúc của Vũ |

Vũ kiểm chéo khúc của Văn. Trong Phase 2, Vũ bàn giao `gid` cho Văn ở frame 12, rồi Văn bàn giao cho Minh ở frame 18.

## Ghép và tự kiểm

Chạy từ gốc repo trong WSL. Trên Windows, thay `python3` bằng `python`.

```bash
python3 tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
python3 tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

Sau khi xử lý khác biệt và ghép lại, chép `nhom_p1.json` thành `nop_bai/p1/nhom.json` hoặc `nhom_p2.json` thành `nop_bai/p2/nhom.json` tương ứng. Chạy tự kiểm cho phase đang nộp.

```bash
python3 tools/kiem_tra.py --phase 1 --so-nguoi 3
python3 tools/kiem_tra.py --phase 2 --so-nguoi 3
```

## Cá nhân

Mỗi thành viên sao chép [mẫu báo cáo cá nhân](report/team/MSSV_HoTen.md) và đặt tên theo MSSV và họ tên, ví dụ `report/team/20241234_NguyenVanAn.md`. Ghi phần việc thực tế và dẫn tới bản JSON trong `goc/` của hai phase cùng các dòng liên quan trong sổ nhóm.
