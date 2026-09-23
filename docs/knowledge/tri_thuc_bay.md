# BẪY ĐÃ VẤP — đừng vấp lại (§7 của `AGENTS.md`)

> Tách từ `AGENTS.md` ngày 19/09/2026 để `AGENTS.md` về dưới trần ~200 dòng (`CLAUDE.md` §12).
> Nội dung giữ nguyên byte, không sửa chữ nào. Đọc on-demand khi chạm việc.

> Ghi bẫy mới vào ĐÂY, không ghi vào `AGENTS.md` (§11 vòng lặp tự học).
> Lỗi đã có bản vá vĩnh viễn trong mã thì xoá khỏi đây: nó là lịch sử, không còn là tri thức.

---

### 7.1. γ chọn sai chỗ làm đảo ngược kết luận khoa học

Báo cáo 31/07 kết luận HNCS **có hại** ở `high_ambiguity` (+22,97 % kích thước tập,
+36,44 % gánh nặng dư thừa). **Không tái lập được.** Đó là sản phẩm của việc chạy HNCS ở
γ = 4,0 trong một kịch bản mà γ chưa từng được chọn trên validation. Khi γ chọn trên luồng
seed tách rời, `high_ambiguity` chọn γ = 0,75 (cây 30) và γ = 0,0 (cây 40); ở mức đó phép
đóng HNCS thoái hoá về họ phẳng và tác hại biến mất.

> Điều này **không** làm yếu luật báo cáo kết quả âm — nó làm luật đó mạnh lên. Phát hiện
> chỉ lộ ra sau khi quy trình chọn tham số được làm cho không rò rỉ.

### 7.2. Lỗi so sánh bằng 0 làm lật một ô quyết định (DEV-005)

`_verdict` trong `experiments/decision_report.py` từng xếp chênh lệch ghép cặp **đúng bằng
0** thành «regression»: nhánh MCSE đòi `mcse > 0`, nhánh tương đối đòi `baseline > 0`, nên
một chỉ số bằng 0 ở cả hai phương pháp rơi xuống `mean < 0` và trả về `worse`. Nó lật
`unbalanced_30/high_ambiguity` từ «neutral» thành «harmful» chỉ vì mỗi chỉ số
`whole_label_rate`. Đã sửa test-first, đã sinh lại bảng quyết định.

### 7.3. Cài baseline ngoài `build_family_sequence` là hỏng tính ghép cặp

Cả CRSVP lẫn HNCS đều đi qua `dart_icd_v2/families.py::build_family_sequence`, nên mọi họ
tập được hiệu chỉnh bằng **cùng một** bộ CRC dual-risk, trên **cùng** dataset và **cùng**
seed. Cài một đường riêng là mất tính ghép cặp — mà so sánh ghép cặp chính là thứ làm cho
kết luận WP3 có giá trị.

### 7.4. CRSVP ở r = 1 vô dụng trên cây này — và đó là bằng chứng cài ĐÚNG

CRSVP-1 trả về toàn bộ không gian nhãn ở **37–85 %** số ca (whole-label rate 0,849 ở
`ood_cross_chapter`). Chính bài gốc mô tả bệnh lý này cho r = 1. Tái lập được nó là bằng
chứng cài **trung thực**. **CRSVP-3 là comparator có nghĩa; CRSVP-1 báo cáo nhưng không
bao giờ dùng làm baseline.**

### 7.5. Randomization quan trọng hơn cả việc chọn họ tập

Thêm số hạng randomization vào APS làm đổi kích thước tập **−68,4 % … −72,5 %** và độ
chính xác **+150 % … +182 %** ở các ô dễ — lớn hơn mọi hiệu ứng quy được cho cấu trúc cây.
Nhưng không đồng đều: độ chính xác **giảm** dưới `ood_cross_chapter`, kích thước tập
**tăng** dưới `overconfident_shift`. Báo cáo cả hai biến thể, không xoá biến thể nào.

### 7.6. Họ dựa trên điểm sụp dưới lệch nhiệt độ; họ dựa trên hạng thì không

`unbalanced_30/overconfident_shift`: APS và RAPS đạt intersection coverage 0,254 và 0,259
so với mục tiêu 0,90, trong khi flat · HNCS · CRSVP-3 giữ 0,959. Hạng bất biến với đổi
nhiệt độ; điểm xác suất tích luỹ thì không. Đây là tính chất của **bài kiểm tra áp lực**,
không phải ưu thế tổng quát của họ dựa trên hạng.

### 7.7. Trong điều kiện dễ, ba họ cho kết quả trùng khít từng bit

`flat`, `hncs` (γ = 0) và `crsvp_r3` cho dự đoán **bit-identical** ở `id_moderate` và
`long_tail`. Thấy ba cột giống hệt nhau không phải lỗi sao chép.

### 7.8. Một chỗ tài liệu còn lệch với thực tế

- `MedicalGraph/README.md` lệch `so_lieu_chot.json` ở MRR/Hit@5 — xem §5.3. Nằm ở repo
  khác nên chưa sửa được từ đây.

> Hai mục còn lại của bản 05/09 đã xử lý xong nên xoá khỏi đây theo §11: số test trong
> `README.md` và `CHANGELOG.md` đã khớp thực tế, và `docs/document/` đã vào git (5 tệp).

### 7.9. Bẫy Windows/PowerShell

Xem `CLAUDE.md` §14. Riêng repo này: luôn gọi `.venv/Scripts/python.exe` từ gốc repo, và
đặt `PYTHONIOENCODING=utf-8` khi output có tiếng Việt.

### 7.10. Ghi đè cả tệp CSV governance làm hỏng diff và mọi phép so bytes

**Triệu chứng.** Chỉ định thêm **một** dòng vào `ARTIFACT_STATUS.csv`, nhưng `git diff
--stat` báo 15 dòng đổi. Đọc kỹ thì không giá trị nào sai.

**Nguyên nhân.** Đọc cả tệp bằng `csv.reader` rồi ghi lại bằng `csv.writer` là **đặt lại
dấu nháy cho toàn bộ tệp**. `QUOTE_MINIMAL` chỉ nháy ô nào bắt buộc phải nháy, nên những ô
vốn có dấu nháy thừa ở các dòng **không liên quan** bị tước mất. Nội dung giữ nguyên, bytes
thì không.

**Cách sửa.** Thêm dòng thì mở chế độ append và ghi đúng dòng đó, đừng đọc rồi ghi lại cả
tệp. Lỡ ghi đè rồi thì lấy lại bytes gốc bằng `git show HEAD:<đường dẫn>` — đây là lệnh
**đọc**. Không dùng `git checkout -- <tệp>`: lệnh đó nằm trong danh sách cấm cứng của
`CLAUDE.md` §9, cần lệnh đích danh cho từng lần.

**Vì sao đáng ghi.** Bốn tệp governance đều được băm trong `MANIFEST.csv`, và quy tắc so
sánh F-01 v1.1 đọc bytes ở tầng một và tầng hai. Một lần đặt lại dấu nháy không đổi giá trị
nào vẫn làm hash đổi và hai tầng đầu báo khác biệt — đúng loại nhiễu mà F-01 cấm diễn giải
thành bất đồng về phương pháp.

---

### 7.11. `Path.write_text` trên Windows đổi LF thành CRLF, làm hash byte thô đổi cả tệp

**Triệu chứng.** Sửa một dòng trong `configs/pilot_analysis.json` bằng
`pathlib.Path.write_text(...)`, `git diff` vẫn sạch (đúng 2 dòng), nhưng
`generate_manifest.py --check` báo tệp `changed` và git cảnh báo «CRLF will be replaced by
LF the next time Git touches it». Cả tệp đã đổi bytes, không phải một dòng.

**Nguyên nhân.** `write_text` mở tệp ở chế độ văn bản với `newline=None`, nên mọi `\n`
thành `\r\n` trên Windows. `git diff` không thấy vì `.gitattributes` đặt `* text=auto
eol=lf` và git chuẩn hoá khi so sánh. `MANIFEST.csv` thì **không** — nó băm bytes thô
(DEV-007), nên nó thấy.

**Cách sửa.** Ghi bằng bytes: `p.write_bytes(s.encode("utf-8"))`, hoặc
`p.write_text(s, newline="\n")` (Python ≥ 3.10), hoặc `open(p, "w", newline="")`. Chuẩn hoá
lại tệp đã hỏng: `p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n"))`.

**Vì sao đúng.** Cùng một lỗi họ với §7.10 và với mục CSV của schema pilot v0.3 §5: repo
này băm bytes thô ở ba chỗ — `MANIFEST.csv`, `select_retest.py` (`inputs_sha256`), và quy
tắc so sánh F-01. Một lần đổi xuống dòng không đổi giá trị nào vẫn làm cả ba báo khác biệt.

**Dấu hiệu nhận ra ngay:** `git diff --stat` gọn mà `generate_manifest.py --check` báo
`changed` cho đúng tệp mình vừa sửa. Kiểm bằng
`python -c "b=open('<tệp>','rb').read();print(b.count(b'\r\n'))"` — phải là 0.

---
