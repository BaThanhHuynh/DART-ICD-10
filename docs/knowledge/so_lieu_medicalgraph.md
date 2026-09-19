# SỐ CỦA MEDICALGRAPH (§5.3 của `AGENTS.md`)

> Tách từ `AGENTS.md` ngày 19/09/2026 để `AGENTS.md` về dưới trần ~200 dòng (`CLAUDE.md` §12).
> Nội dung giữ nguyên byte, không sửa chữ nào. Đọc on-demand khi chạm việc.

---

### 5.3. Số của MedicalGraph — nguồn `MedicalGraph/docs/so_lieu_chot.json`

🔴 **Không lấy số MedicalGraph từ `README.md` của repo đó.** README và `so_lieu_chot.json`
lệch nhau ở MRR/Hit@5 (0,064 / 11,60 % so với 0,0442 / 6,63 %) vì có **hai lượt chạy khác
nhau cùng cho Hit@1 = 3,31 %**. `so_lieu_chot.json` là of-record và ghi rõ cảnh báo này.

| Chỉ số | Giá trị | Mẫu |
|---|---|---|
| Hit@1 cùng phân phối (tập tổng hợp) | 87,67 % | báo cáo 31/07 |
| Hit@1 tập độc lập bác sĩ gán | 3,31 % | n = 181 |
| κ hai bác sĩ, cấp chương (1 ký tự) | 0,6498 | n = 189 |
| κ hai bác sĩ, cấp mã 3 ký tự | 0,4706 | n = 189 |
| κ hai bác sĩ, cấp mã đầy đủ | 0,3402 | n = 189 |
| κ cấp 3 ký tự, lát cắt thẩm định | 0,4074 | n = 80 |
| Nhãn tự sinh trùng phần bác sĩ đồng thuận | ≈ 30 % | báo cáo 31/07 |
| F1 NER triệu chứng | ≈ 0,4984 | báo cáo 31/07 |

**Hai giá trị κ (0,47 và 0,41) đều đúng, trên hai mẫu khác nhau.** Thấy 0,41 không có
nghĩa là ai đó ghi sai — phải xem nó thuộc mẫu nào.

**Khoảng cách 87,67 % → 3,31 % là toàn bộ lý do DART-ICD tồn tại.** Cùng một hệ thống:
87,67 % khi đề thi do chính hệ thống ra, 3,31 % khi đề thi do bác sĩ ra.

---
