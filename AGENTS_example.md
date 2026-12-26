# AGENTS_example.md — mẫu sổ tri thức cá nhân

> **Cách dùng.** Chép tệp này thành `AGENTS.md` ở gốc repo, rồi tự điền phần của mình.
>
> ```bash
> cp AGENTS_example.md AGENTS.md
> ```
>
> `AGENTS.md` **đã được `.gitignore`** nên nó ở lại máy bạn, không lên git, không ai khác
> đọc. Đó là chỗ để ghi cả những quan sát còn dở dang mà bạn chưa muốn đưa vào báo cáo.
>
> 🔴 **Đặt tên đúng là `AGENTS.md`.** Đặt `AGENTS_TriTam.md` hay `agents.md` thì mẫu ignore
> **không bắt**, và ghi chú riêng của bạn sẽ bị commit lên. Kiểm bằng:
> ```bash
> git check-ignore -v AGENTS.md
> ```
>
> **Vì sao mỗi người một sổ.** Tri thức đắt nhất của dự án này không nằm trong mã — nó nằm
> ở những chỗ «tưởng thế mà không phải». Không ghi lại thì mỗi lỗi khó phải trả giá nhiều
> lần, bởi nhiều người. Ghi ngắn cũng được, nhưng phải ghi **ngay lúc còn nhớ**.

---

## PHẦN A — DÙNG CHUNG (giữ nguyên, đừng sửa)

🔴 **Trước khi làm, đọc `rules/LUAT_CHUNG.md`, `rules/DUNG_AI.md` và tệp `rules/` của gói việc đang làm.** Lệch với sổ này thì theo
`rules/`.

Bốn mục A1–A4 giống nhau ở sổ của mọi người. Đọc kỹ một lần rồi để đó tra cứu.

### A1. Dự án là gì

**DART-ICD** — dự đoán **tập** có kiểm soát rủi ro, nhận biết bất đồng chuyên gia, trên
cây phân loại kiểu ICD-10, cho chẩn đoán phân biệt từ triệu chứng tiếng Việt.

Kế thừa từ **MedicalGraph / MedKG-HRR**, nhưng **không phải phiên bản 2** — là đổi bài
toán. Lý do đầy đủ: `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §1.

**Stack:** Python · numpy · `unittest` (**không dùng pytest**). Không Neo4j, không FAISS,
không mô hình học sâu — đây là repo mô phỏng thống kê thuần.

🔴 **Mọi nhãn và mọi cây trong repo này là TỔNG HỢP.** Không có dữ liệu bệnh nhân, không
có ICD codebook thật, không có bằng chứng lâm sàng nào.

### A2. Lệnh chạy

```bash
.venv/Scripts/python.exe -m pip install -e .
```

```bash
.venv/Scripts/python.exe -m unittest discover -s tests -v
```

**Tái lập kết quả xác nhận — THỨ TỰ BẮT BUỘC.** γ được chọn trên luồng seed tách rời và
khoá vào tệp **trước** khi bất kỳ lượt xác nhận nào đọc tới. Chạy sai thứ tự là để việc
chọn tham số rò rỉ vào phép so sánh:

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/validation_gamma.json --output results/validation_gamma
```

```bash
.venv/Scripts/python.exe experiments/select_gamma.py
```

```bash
sh experiments/run_confirmatory.sh
```

```bash
.venv/Scripts/python.exe experiments/decision_report.py
```

`select_gamma.py` **từ chối khoá** nếu `seed_offset` validation chồng lấn luồng seed xác
nhận. Đó là tính năng, không phải lỗi.

**Trên Windows:** luôn gọi `.venv/Scripts/python.exe` **từ gốc repo**, và đặt
`PYTHONIOENCODING=utf-8` khi output có tiếng Việt.

### A3. Cần số nào thì đọc tệp nào

🔴 **Không chép số vào sổ riêng.** Chép là đến lúc số gốc đổi thì sổ bạn thành sai mà
không ai biết. Ghi **đường dẫn**, không ghi giá trị.

| Cần biết | Đọc |
|---|---|
| γ đã chọn theo (cây, kịch bản) | `governance/LOCKED_PARAMETERS.json` → `selected_gamma` |
| Kết quả 12 ô xác nhận | `results/confirmatory/decision_table.csv` |
| So sánh ghép cặp (336 dòng) | `results/confirmatory/paired_comparisons.csv` |
| Kết luận WP3 và lý lẽ | `docs/DECISION_WP3.md` |
| Hạn chế còn mở | `docs/KNOWN_LIMITATIONS.md` |
| Protocol đã khoá trước khi chạy | `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` |
| Artifact nào dùng được vào việc gì | `governance/ARTIFACT_STATUS.csv` |
| Sai lệch protocol đã ghi nhận | `governance/DEVIATION_LOG.csv` |
| Việc của mình là gì | `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3 |
| Toàn bộ WP1–WP11 chi tiết | `docs/document/DART_ICD_HuongDan_ChiTiet_CacViec_TiepTheo_31-07-2026.docx` |

### A4. Luật cứng — phá là hỏng kết quả, không phải hỏng style

**Sáu nguyên tắc bắt buộc**

1. **Không thay đổi** `A_sup`, `A_cond`, `q_vote`, `q_sup` trong pilot nếu chưa có biên bản
   sửa protocol.
2. **Không dùng cùng một tập dữ liệu** để chọn mô hình, chọn γ, hiệu chỉnh conformal và
   đánh giá cuối.
3. **Không tuyên bố guarantee trên OOD.** Chỉ báo cáo coverage thực nghiệm, hoặc kết quả
   sau tái hiệu chỉnh.
4. **Không gọi nhiệm vụ này là clinical coding hoặc chẩn đoán tự động.**
5. **Không chọn lọc chỉ các kịch bản HNCS có lợi.** Phải báo cáo cả kết quả âm.
6. **Mọi thay đổi** mã, guideline, sổ mã, dữ liệu phải có phiên bản, ngày khoá và log sai
   lệch.

**Ba điều cấm tuyên bố**

- **Không tuyên bố tính mới.** WP2 chưa làm. Cấm chữ «first» · «novel» · «đầu tiên».
- **Không tuyên bố gì về lâm sàng.** Mọi bằng chứng là mô phỏng tổng hợp.
- **Không tuyên bố bảo đảm dưới OOD.** Số đo thật: `ood_cross_chapter` coverage tụt về
  **0,53** so với mục tiêu 0,90. Mọi phương pháp đều hỏng, như chúng phải thế.

---

## PHẦN B — BẪY CHUNG ĐÃ VẤP (giữ nguyên, và bổ sung khi gặp cái mới)

Bốn bẫy dưới đây đã tốn thời gian thật của dự án. Đọc trước khi bắt tay.

### B1. γ chọn sai chỗ làm ĐẢO NGƯỢC kết luận khoa học

Báo cáo 31/07 kết luận HNCS **có hại** ở `high_ambiguity` (+22,97 % kích thước tập).
**Không tái lập được.** Đó là sản phẩm của việc chạy HNCS ở γ = 4,0 trong một kịch bản mà
γ chưa từng được chọn trên validation. Khi γ chọn trên luồng seed tách rời,
`high_ambiguity` chọn γ = 0,75 và tác hại biến mất.

> Bài học: một kết luận «phương pháp X có hại» có thể chỉ là **tham số của X chọn sai
> chỗ**. Trước khi kết luận về phương pháp, kiểm xem tham số của nó được chọn ở đâu.

### B2. Cài baseline ngoài `build_family_sequence` là hỏng tính ghép cặp

Cả CRSVP lẫn HNCS đều đi qua `dart_icd_v2/families.py::build_family_sequence`, nên mọi họ
tập được hiệu chỉnh bằng **cùng một** bộ CRC dual-risk, trên **cùng** dataset và **cùng**
seed. Cài một đường riêng là mất tính ghép cặp — mà so sánh ghép cặp chính là thứ làm cho
kết luận WP3 có giá trị.

### B3. Chênh lệch đúng bằng 0 từng bị xếp nhầm thành «xấu đi» (DEV-005)

`_verdict` trong `experiments/decision_report.py`: nhánh MCSE đòi `mcse > 0`, nhánh tương
đối đòi `baseline > 0`, nên một chỉ số **bằng 0 ở cả hai phương pháp** rơi xuống
`mean < 0` và trả về `worse`. Nó lật một ô từ «neutral» thành «harmful». Đã sửa.

> Bài học: khi viết hàm phân loại kết quả, **ca bằng 0 là ca phải test riêng**.

### B4. Kết quả trùng khít nhau không phải lỗi sao chép

Trong điều kiện dễ (`id_moderate`, `long_tail`), `flat`, `hncs` (γ = 0) và `crsvp_r3` cho
dự đoán **trùng khít từng bit**. Thấy ba cột giống hệt nhau thì đừng đi tìm bug.

Tương tự: **CRSVP ở r = 1 trả về toàn bộ không gian nhãn ở 37–85 % số ca.** Chính bài gốc
mô tả bệnh lý này cho r = 1 — tái lập được nó là bằng chứng cài **đúng**. CRSVP-3 mới là
comparator có nghĩa.

---

## PHẦN C — CỦA RIÊNG BẠN (điền từ đây trở xuống)

```
Tên:            <Trí Tâm / Minh Hiền / Văn Hoàng / Bá Thành>
Mảng phụ trách: <literature + algorithm / statistics / data + annotation QC / điều phối>
Bắt đầu ghi:    <DD/MM/YYYY>
```

### C1. Việc của tôi — bản rút gọn

Chép từ `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3 phần của mình, rút thành danh sách việc
kèm trạng thái. Cập nhật mỗi tuần.

| Mã việc | Nội dung | Trạng thái | Sản phẩm phải nộp |
|---|---|---|---|
| | | ⬜ chưa bắt đầu · 🔄 đang làm · ✅ xong · ⛔ bị chặn | |
| | | | |

### C2. Lệnh tôi hay chạy

Ghi lại lệnh **đã chạy được**, kèm đường dẫn đầy đủ. Đừng bắt mình nhớ lại tuần sau.

```bash
# ví dụ
```

### C3. Bẫy tôi đã vấp

🔴 **Đây là mục quan trọng nhất của sổ.** Ghi **ngay khi vừa gỡ xong**, đừng để đến cuối
tuần. Bốn dòng, đúng thứ tự này:

```
Triệu chứng   : mình thấy gì (dán nguyên văn thông báo lỗi nếu có)
Nguyên nhân   : hoá ra là gì
Cách sửa      : làm gì thì hết
Vì sao đúng   : vì sao cách đó đúng chứ không phải may
```

Dòng «vì sao đúng» là dòng dễ bỏ nhất và cũng có giá nhất — không có nó thì lần sau bạn
lặp lại cách sửa mà không biết nó có còn áp dụng được không.

**Bẫy nào hoá ra cả nhóm cần biết thì báo Bá Thành** để đưa vào phần B của mẫu này. Bẫy
nào đã có bản vá vĩnh viễn trong mã thì **xoá khỏi sổ** — nó là lịch sử, không còn là tri
thức.

**Bẫy #1**

```
Ngày         :
Triệu chứng  :
Nguyên nhân  :
Cách sửa     :
Vì sao đúng  :
```

**Bẫy #2**

```
Ngày         :
Triệu chứng  :
Nguyên nhân  :
Cách sửa     :
Vì sao đúng  :
```

### C4. Giả định tôi đang dùng

Chỗ nào thiếu thông tin mà bạn **tự quyết** thì ghi vào đây, kèm hướng đã quyết. Đến kỳ
báo cáo thì chép sang mục 4 của báo cáo.

Ghi cả **điều kiện làm giả định đó sai** — để biết lúc nào phải xem lại.

| Ngày | Giả định | Vì sao phải giả định | Sai khi nào |
|---|---|---|---|
| | | | |

### C5. Câu hỏi cần hỏi

Đừng ôm câu hỏi. Ghi vào đây, hỏi ở buổi họp gần nhất, rồi ghi câu trả lời lại.

| Ngày hỏi | Câu hỏi | Hỏi ai | Trả lời | Ngày trả lời |
|---|---|---|---|---|
| | | | | |

### C6. Kết quả âm

🔴 **Mục này phải có nội dung mỗi tuần**, kể cả khi nội dung là «tuần này không có».

Kết quả âm là: thử một hướng và nó không chạy · một giả thuyết bị bác bỏ · một cách làm
hoá ra chậm hơn cách cũ · một baseline hoá ra không cài được. **Đây là dữ liệu, không phải
thất bại.** Xem B1 — kết luận sai của báo cáo 31/07 chỉ lộ ra vì nhóm giữ lại kết quả âm.

| Ngày | Đã thử gì | Kết quả | Rút ra được gì |
|---|---|---|---|
| | | | |

### C7. Nhật ký làm việc

Mỗi lần ngồi vào việc, một dòng. Đến kỳ báo cáo thì đây là nguyên liệu sẵn có, khỏi phải
nhớ lại.

| Ngày | Làm gì | Xong đến đâu | Vướng gì |
|---|---|---|---|
| | | | |

---

## PHẦN D — ĐẾN KỲ NỘP BÁO CÁO

Báo cáo nộp vào `docs/`, tên `BAOCAO_<Tên>_<YYYY-MM-DD>.md`, đúng sáu mục:

```markdown
# Báo cáo <Tên> — <YYYY-MM-DD>

## 1. Đã làm
<việc + tệp sản phẩm + đường dẫn trong repo>

## 2. Cách kiểm chứng
<chạy lệnh gì, so với cái gì, kết quả ra sao — dán output thật>

## 3. Chưa làm được
<việc + lý do + đang vướng ở đâu>

## 4. Giả định đã dùng
<chép từ C4>

## 5. Kết quả âm / điều không như mong đợi
<chép từ C6 — bắt buộc có nội dung>

## 6. Đề xuất việc tiếp theo
<việc nên làm tiếp, và vì sao>
```

**Nộp kèm dữ liệu thật.** Báo cáo không có dữ liệu kèm theo thì không tính là hoàn thành.
Danh sách dữ liệu phải nộp theo từng người: `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §4.1.

**Ba câu không được viết trong mục 2:** «chắc là chạy được» · «về cơ bản đã xong» · «đã
kiểm tra sơ bộ». Cả ba đều thuộc mục 3, không thuộc mục 2.
