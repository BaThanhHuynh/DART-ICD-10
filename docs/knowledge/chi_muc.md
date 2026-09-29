# CHỈ MỤC `knowledge/` — mã mục nằm ở tệp nào

> Sinh tự động bởi `python ~/.claude/harness/harness.py chi-muc knowledge` lúc 2026-09-29T10:32:26. **Đừng sửa tay.**
> Cách tra: tìm mã ở bảng dưới rồi mở đúng tệp đó. Cần nguyên văn thì `grep -n "### <mã>" <tệp>`.
> Bảng chỉ nói mục nào ở đâu. **Nội dung và số liệu ở tệp gốc — đừng chép sang đây.**

**16 mã mục trong 5 tệp.**

| Mã | Tệp | Dòng | Tiêu đề |
| --- | --- | ---: | --- |
| `5.1` | [`tham_so_xac_nhan.md`](tham_so_xac_nhan.md) | 10 | Tham số của lượt xác nhận |
| `5.3` | [`so_lieu_medicalgraph.md`](so_lieu_medicalgraph.md) | 8 | Số của MedicalGraph — nguồn `MedicalGraph/docs/so_lieu_chot.json` |
| `6.3` | [`luat_pilot.md`](luat_pilot.md) | 11 | Năm việc không được làm trong 30 ngày đầu |
| `7.1` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 11 | γ chọn sai chỗ làm đảo ngược kết luận khoa học |
| `7.2` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 22 | Lỗi so sánh bằng 0 làm lật một ô quyết định (DEV-005) |
| `7.3` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 30 | Cài baseline ngoài `build_family_sequence` là hỏng tính ghép cặp |
| `7.4` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 37 | CRSVP ở r = 1 vô dụng trên cây này — và đó là bằng chứng cài ĐÚNG |
| `7.5` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 44 | Randomization quan trọng hơn cả việc chọn họ tập |
| `7.6` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 51 | Họ dựa trên điểm sụp dưới lệch nhiệt độ; họ dựa trên hạng thì không |
| `7.7` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 58 | Trong điều kiện dễ, ba họ cho kết quả trùng khít từng bit |
| `7.8` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 63 | Một chỗ tài liệu còn lệch với thực tế |
| `7.9` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 71 | Bẫy Windows/PowerShell |
| `7.10` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 76 | Ghi đè cả tệp CSV governance làm hỏng diff và mọi phép so bytes |
| `7.11` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 98 | `Path.write_text` trên Windows đổi LF thành CRLF, làm hash byte thô đổi cả tệp |
| `7.12` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 132 | Bộ test báo 9 lỗi, một lỗi không phải lỗi mã: thiếu `PYTHONHASHSEED=0` |
| `7.13` | [`tri_thuc_bay.md`](tri_thuc_bay.md) | 158 | Dựng `MANIFEST.csv` khi cây còn thay đổi chưa commit: mã băm không kiểm lại được từ git |
