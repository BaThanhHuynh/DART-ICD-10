# Bản nháp WP4 · WP5 · WP6 cho Văn Hoàng — 2026-09-10

- **Người soạn:** trợ lý AI, theo yêu cầu của người dùng phiên này.
- 🔴 **Đây KHÔNG phải báo cáo của Văn Hoàng.** Văn Hoàng đọc, sửa, nhận trách nhiệm từng
  phần, rồi mới nộp dưới tên `BAOCAO_VanHoang_<YYYY-MM-DD>.md`. Mọi nội dung lâm sàng
  **chưa được bác sĩ nào duyệt**.
- **Khung:** §4.2 của `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` (sáu mục).

---

## 1. Đã làm

| Việc (§3.6) | Sản phẩm | Trạng thái |
|---|---|---|
| **V1** — 20–25 mã ứng viên | `du_lieu/20260910_WP4_CANDIDATE_CODES_v0.1.csv` | Nháp: 23 mã (22 mã thuộc 3 chương K · N · A, cộng O00 để hội đồng thấy khoảng trống). Gợi ý 15 mã cho shortlist |
| **V2** — audit độ phủ MedicalGraph | `du_lieu/20260910_WP4_MEDICALGRAPH_AUDIT_v0.1.csv` (theo mã) · `..._AUDIT_DETAIL_v0.1.csv` (theo bệnh) | Xong phần tính được. 29 đề xuất sửa ánh xạ (20 chuyển mã · 6 ra ngoài sổ · 3 cần kiểm) — **chưa người mã hoá nào duyệt** |
| **V3** — sổ mã 10 trường | `du_lieu/20260910_WP4_CODEBOOK_DRAFT_v0.1.csv` (sinh từ `..._CODEBOOK_NOTES_v0.1.csv` viết tay + số liệu audit) | Nháp v0.1 cho cả 23 mã, để hội đồng so sánh trước khi chọn |
| **V4** — 20 ca đào tạo | `du_lieu/20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv` (gửi bác sĩ) · `..._KEY_RESEARCHER_ONLY_v0.1.csv` (**không gửi**) | Nháp, ca tổng hợp, đúng bảng 7.1: 5 · 5 · 4 · 3 · 3 |
| **V5** — thử guideline với 3 bác sĩ | — | **Không làm được** — cần người |
| **V6** — 6 hồ sơ dữ liệu/đạo đức | `file_nop/20260910_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.1.md` | Nháp đủ 6 hồ sơ + checklist mục 16.1. Chưa nộp HĐĐĐ |
| **V7** — kỷ luật tên tệp | mọi tệp trên | Theo `YYYYMMDD_<WP>_<artifact>_vX.Y` |
| VH-1…VH-4 của Minh Hiền | `du_lieu/20260910_WP5_TRA_LOI_SCHEMA_VH1-VH5_v0.1.md` | VH-2, VH-4 trả lời được từ tài liệu gốc; VH-3 là đề xuất; VH-1 bị chặn (xem mục 5). Thêm VH-5 |

**Cụm lâm sàng được chọn: đau bụng — tiêu hoá · tiết niệu · sinh dục nữ** (chương K, N, A).
Lý do: các chẩn đoán phân biệt vắt ngang ba chương (đau hố chậu phải: K35 · N70 · N83 · N20),
nên bất đồng thực chất xuất hiện tự nhiên. Dữ liệu bác sĩ của MedicalGraph cũng cho thấy
các cặp nhầm lặp lại nằm đúng ở đây: N30–N39, N30–R30, K29–R10, K58–K59, I84–K64.

**Gợi ý shortlist 15 mã** (hội đồng quyết, không phải trợ lý): K21 · K29 · K30 · K35 · K58 ·
K59 · K64 · K80 · K81 · K85 · N10 · N20 · N30 · N70 · A09. Dự phòng: K27 · K60 · N41 · N83 · N94.
Không đưa vào: K52 · N39 · O00 (lý do trong cột `selection_rationale`).

---

## 2. Cách kiểm chứng

Chạy từ gốc repo, `PYTHONIOENCODING=utf-8`:

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260910_WP4_audit_medicalgraph_v0.1.py
```

Output thật (log đầy đủ: `du_lieu/20260910_WP4_AUDIT_OUTPUT_v0.1.txt`; hash đầu vào/đầu ra:
`du_lieu/20260910_WP4_AUDIT_PROVENANCE_v0.1.json`):

```
Ứng viên: 23 mã · gợi ý shortlist: 15 mã
Nhãn bác sĩ (n200 + n80): 269 ca có đủ 2 nhãn · đồng thuận 3 ký tự 123 · bất đồng 146, trong đó 65 ca có mã chương R/Z
mã    neo  ra  vào  sau  tc+  đoạn  BS lệch  mức
K21     3   0    0    3   35    15  10    6  tốt
K27     0   0    4    4   60    39   0    0  tốt
K29    11   4    0    7   73    46   3    3  tốt
K30     0   0    0    0    0     0   0    0  thiếu
K35     1   0    2    3   28    25   1    0  tốt
K52     0   0    1    1   10     9   1    1  chấp nhận được
K58     1   0    3    4   50    33   2    1  tốt
K59     3   1    0    2   28    19   1    1  tốt
K60     1   0    0    1    3    12   0    0  thiếu
K64     1   0    0    1    8     8   3    2  chấp nhận được
K80     5   0    0    5   35    44   2    2  tốt
K81     1   0    0    1   13    10   0    0  chấp nhận được
K85     3   0    0    3   14    13   0    0  tốt
N10     0   0    2    2   36    17   0    0  tốt
N20     3   1    0    2   29    15   1    1  tốt
N30     2   0    0    2   19    16   7    6  tốt
N39     1   0    2    3   39    23   6    6  tốt
N41     1   0    0    1   17     9   2    2  chấp nhận được
N70     2   0    0    2   31     9   0    0  tốt
N83     3   1    1    3   23    18   0    0  tốt
N94     1   1    1    1    9     6   0    0  chấp nhận được
A09     0   0    4    4   44    38   5    1  tốt
O00     2   0    0    2   12     9   0    0  tốt
```

*neo* = số bệnh KG đang neo vào mã · *ra/vào* = số bệnh sẽ rời/về nếu áp đề xuất sửa ánh xạ ·
*sau* = sau khi sửa · *tc+* = số triệu chứng dương duy nhất · *đoạn* = số đoạn văn bản RAG ·
*BS* = số ca có bác sĩ dùng mã · *lệch* = số ca hai bác sĩ khác mã 3 ký tự.

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260910_WP4_WP5_verify_v0.1.py
```

```
15 PASS · 0 FAIL
```

Kiểm: 10 trường bắt buộc · 12–15 mã shortlist trong 2–3 chương · bản mù không lộ nhãn, không
có SĐT/email/URL · phân bổ bảng 7.1 · mỗi ca thoả ràng buộc lớp (≤ 3 supported, không mã nào
ở hai lớp, insufficient không có supported) · phủ định 12/20 và diễn đạt đời thường 17/20, rải
trên cả 5 loại ca. Log: `du_lieu/20260910_WP4_WP5_VERIFICATION_v0.1.txt`.

**Không đụng vùng của người khác:** không sửa dữ liệu MedicalGraph, không chép văn bản ca bệnh
nào của bộ nhãn bác sĩ vào repo (script chỉ đếm mã).

---

## 3. Chưa làm được

| Việc | Vì sao | Chờ ai |
|---|---|---|
| V5 — 3 bác sĩ gán 20 ca, debrief, protocol v1.2 | Cần người; cần protocol v1.1 | Văn Hoàng liên hệ bác sĩ |
| Sổ mã v1.0 | Cần hội đồng chọn 12–15 mã và bác sĩ duyệt ghi chú lâm sàng | Hội đồng · bác sĩ |
| Đối chiếu tên với văn bản 4469 gốc | Tên lấy từ `MedicalGraph/data/raw/ICD10_Reference.csv` (13.081 dòng, of-record theo `so_lieu_chot.json`); không có bản văn bản gốc. 3 tên bị gắn cờ: K60, K64, N10 | Văn Hoàng |
| Nộp hồ sơ WP6 | Cần tên đơn vị, HĐĐĐ, danh sách người, thời hạn lưu trữ | Bá Thành · Văn Hoàng |
| Duyệt 29 đề xuất sửa ánh xạ MedicalGraph | Là đánh giá mã hoá của trợ lý | Người mã hoá hoặc bác sĩ |

---

## 4. Giả định đã dùng

| Giả định | Sai khi nào |
|---|---|
| Loại chương R (triệu chứng) và Z (lý do tiếp xúc) khỏi sổ mã; ca chỉ có triệu chứng thì đi vào CONDITIONAL hoặc INSUFFICIENT | Hội đồng muốn đo cả bất đồng «mã bệnh vs mã triệu chứng» |
| Taxonomy «hiện hành» = danh mục theo 4469/QĐ-BYT 2020 | Có văn bản mới thay thế tại thời điểm triển khai (mục 6.2 đòi đóng băng theo bản hiện hành) |
| A09 gộp mọi nhiễm trùng ruột không rõ tác nhân (A00–A08) | Hội đồng muốn giữ mã tác nhân |
| Ngưỡng mức độ phủ: *tốt* = ≥ 2 bệnh, ≥ 10 triệu chứng, ≥ 6 đoạn; *chấp nhận được* = ≥ 1 bệnh, ≥ 5 triệu chứng | Chỉ để xếp thứ tự, **không** phải ngưỡng khoa học. Hội đồng đặt ngưỡng khác thì chạy lại script |
| Dùng `confidence` trong `ICD10_Medical_Mapping.json` thay cột `icd10_confidence` của CSV | — (cột CSV hỏng, xem mục 5) |
| 20 ca đào tạo chỉ dùng mã trong shortlist gợi ý | Hội đồng bỏ mã nào thì phải sửa các ca dùng mã đó |
| Người đọc các tệp này là nhóm nghiên cứu | Bản khoá `*_RESEARCHER_ONLY_*` lọt tới bác sĩ → hỏng làm mù |

---

## 5. Kết quả âm / điều không như mong đợi

1. **K30 nằm trong shortlist gợi ý nhưng độ phủ KG bằng 0** — trái tiêu chí 6.2 («MedicalGraph
   có độ phủ triệu chứng và provenance chấp nhận được»). Giữ vì K29 ↔ K30 là chỗ bất đồng lâm
   sàng thực chất rõ nhất của tiêu hoá trên. Hội đồng chọn: giữ như ngoại lệ có ghi lý do, hay
   thay bằng K27.
2. **Ánh xạ ICD của MedicalGraph sai nhiều trong đúng cụm này.** 29 bản ghi cần sửa hoặc kiểm,
   có những lỗi khác chương: «thống kinh» → G40 (động kinh), «co thắt đại tràng» → J38.5 (co
   thắt thanh quản), «tiêu chảy» → Y53.6, «co thắt tâm vị» → N94.2 (co thắt âm đạo), «sỏi tụy»
   → N20.0 (sỏi thận). Hệ quả: K27, N10, A09 có **0 bệnh neo đúng** dù KG có đủ khái niệm.
   Nếu WP10 dùng MedicalGraph làm đặc trưng cho cấu hình `Text + KG`, lỗi này đi thẳng vào mô
   hình. Cần báo cho người giữ repo MedicalGraph.
3. **Cột `icd10_confidence` của `medical_data_cleaned.csv` hỏng do mất dấu thập phân:** 0,9886 →
   «10», 0,7155 → «725», 0,4866 → «4866». Không so được giữa các dòng.
4. **44 % bất đồng giữa hai bác sĩ MedicalGraph là bất đồng mức mã (R/Z).** 65/146 ca bất đồng
   có ít nhất một mã chương R hoặc Z. Nghĩa là κ = 0,47 của MedicalGraph đo lẫn cả bất đồng
   taxonomy. Nếu sổ mã DART giữ mã triệu chứng, G3 (≥ 50 % bất đồng do guideline/taxonomy) có
   nguy cơ bị kích hoạt vì chính thiết kế sổ mã.
5. **VH-1 không trả lời được: workbook v1.1 và annotation protocol v1.1 không tồn tại trên
   máy.** `governance/ARTIFACT_STATUS.csv` ghi cả hai là `complete`. Hoặc tệp nằm ở máy khác,
   hoặc chưa bao giờ vào repo — trạng thái governance đang nói một điều repo không chứng minh được.
6. **Khoảng cách test–retest lệch:** hướng dẫn 31/07 §9.1 ghi ≥ 2 tuần; go/no-go v1.0 khoá ≥ 7
   ngày, chưa có deviation.
7. **Protocol thiếu nhãn cho ca ngoài sổ mã (VH-5)** — lộ ra khi soạn TR17. Không xử lý thì tỷ
   lệ INSUFFICIENT bị thổi phồng và G6 có thể kích hoạt sai lý do.
8. **Provenance của KG chỉ ở mức nguồn** (tamanhhospital.vn / vinmec.com theo
   `ASSETS_MANIFEST.md`); các đoạn văn bản không có URL cấp bản ghi. Trường «nguồn» của
   `MedicalGraph coverage` vì vậy không truy được tới từng trang.

---

## 6. Đề xuất việc tiếp theo

1. **Văn Hoàng** đọc toàn bộ gói, sửa chỗ không đồng ý, rồi nộp dưới tên mình.
2. **Tìm workbook và protocol v1.1** — hỏi người soạn bộ tài liệu 31/07. Không có hai tệp đó
   thì V5 không có công cụ để chạy.
3. **Bác sĩ** rà ghi chú lâm sàng của 23 mã và 20 ca (cột `clinical_review_status`).
4. **Hội đồng chọn 12–15 mã**, kèm bốn quyết định: loại R/Z · ngoại lệ K30 · bỏ N39 · quy tắc N70
   vs N73. Sau đó ký sổ mã v1.0.
5. **Bá Thành:** deviation cho khoảng cách test–retest; quyết VH-5; ghi `ARTIFACT_STATUS` cho
   các bản nháp này ở trạng thái `draft`; sửa trạng thái workbook/protocol v1.1 nếu không tìm
   lại được.
6. Sau bước 3–4: hẹn 3 bác sĩ cho V5. Đo thời gian mỗi ca, debrief, **không sửa nhãn gốc**.
