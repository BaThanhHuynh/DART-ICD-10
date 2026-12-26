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

Đối chiếu bổ sung DEV-018, ghép theo dataset seed, cho thấy APS randomized so với APS không
randomized đổi kích thước tập **−63,8 % … −68,7 %** và độ chính xác **+143,3 % … +173,9 %** ở
`id_moderate`/`long_tail` trên hai cây. Đổi lại, khối lượng chuyên gia bị bỏ sót (MM)
**tăng** +0,043 … +0,070 (tuyệt đối) ở cả tám cặp ô dễ (APS/RAPS × bốn ô), trong khi IC chỉ
tăng +0,006 … +0,011. Dưới `high_ambiguity` và `q_mismatch`, kích thước tập giảm 11–24 % và độ chính
xác tăng 31–64 %. Đây là kết quả supplementary, không thay of-record; cần xem đồng thời IC/MM và kết
quả OOD. Số cũ ở đây là số của **một** lần rút U dùng chung cho mọi ô, mọi cây, mọi seed (biên bản
v1.6 QĐ3), nên đã thay bằng số bổ sung; số cũ vẫn còn trong lịch sử git. Nhưng không đồng đều: độ
chính xác **giảm** 24,1–30,8 % (APS) và 25,7–32,1 % (RAPS) dưới `ood_cross_chapter`, kích thước tập
**tăng** 45,6–50,2 % (APS) và 44,1–46,4 % (RAPS) dưới `overconfident_shift`. Các khoảng là min–max
qua các ô, không phải khoảng tin cậy; MCSE từng ô nằm trong báo cáo WP3B v1.4. Báo cáo cả hai biến
thể, không xoá biến thể nào.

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

**Tái phát 23/09:** dòng DEV-021 thêm vào `governance/DEVIATION_LOG.csv` mang CRLF — một
dòng CRLF trong tệp LF. Phát hiện và chuẩn hoá 26/09. Thêm dòng vào CSV governance xong thì
chạy ngay lệnh kiểm ở trên.

**Tái phát 26/09 (lần 2):** công cụ ngoài repo cũng dính. `python ~/.claude/harness/harness.py
chi-muc history history/CHI_MUC.md --ghi-de` ghi `history/CHI_MUC.md` toàn dòng CRLF (45/45).
Dấu hiệu: `git diff` cảnh báo «CRLF will be replaced by LF» ngay sau khi dựng chỉ mục.
**Đã vá 27/09** ở harness chung: `chi_muc()` trong `harness.py` ghi với `newline="\n"`.
Chỉ mục dựng ra nay là LF; vẫn đếm CR một lần sau khi dựng.

### 7.12. Bộ test báo 9 lỗi, một lỗi không phải lỗi mã: thiếu `PYTHONHASHSEED=0`

**Triệu chứng.** Từ commit `2b14e23` (24/09, thêm `tests/test_randomized_u.py`), lệnh test
chuẩn báo 212 test, 9 lỗi. Tám lỗi là test 1–3 (subtest aps/raps × grid) — cố ý đỏ trên mã
U cũ, chờ áp bản vá DEV-018. Lỗi thứ chín là `test_5_deterministic_families_and_metrics_are_bit_identical`,
hai dict lệch nhau ở một số thực dạng hex (`0x1.1d71…` với `0x1.205c…`).

**Nguyên nhân.** `test_5` so với mốc đóng băng `tests/fixtures/dev018_deterministic_baseline.json`,
sinh dưới `PYTHONHASHSEED=0`. Ảnh chụp của họ tất định (flat/HNCS/CRSVP) đổi theo hash seed
của Python. Tính chất này có sẵn trong mã, không do DEV-018 gây ra. DEV-012 phương án A đã buộc
mọi lượt chạy lại ghi `PYTHONHASHSEED`.

**Dòng gây ra (khoanh 30/11/2026).** `dart_icd_v2/simulation.py:146`, hàm `_simulate_annotators`: duyệt
`latent_supported` (một `frozenset` chuỗi, thứ tự theo hash) và rút `rng.random()` cho từng nhãn. Đổi hash seed thì
nhãn bị người gán bỏ sót đổi, nên tập `A_sup`, `q` của ca đổi, kéo theo kết quả chạy và γ chọn. Ba họ tập
(flat/HNCS/CRSVP) tự chúng **không** phụ thuộc hash: cùng xác suất thì cùng đầu ra. Đo trên 200 ca, hash seed 0/1/2:
mã hiện tại ra ba mã băm ca khác nhau; thay bằng `sorted(latent_supported)` thì cả ca lẫn kết quả ba họ giống nhau
ở cả ba seed. Vá dòng này **đổi dữ liệu** kể cả dưới `PYTHONHASHSEED=0`, nên là lượt chạy mới, cần dòng DEV (câu
hỏi 4 cho GVHD, D01 v1.1 mục 5). Chưa vá.

**Cách sửa.** Chạy với `PYTHONHASHSEED=0` — lệnh ở `AGENTS.md` §3 đã sửa 26/09. PowerShell:
`$env:PYTHONHASHSEED="0"` trước lệnh. Biến phải đặt trước khi trình thông dịch khởi động;
đặt trong mã test là quá muộn. Môi trường chuẩn cho kiểm 5 là Python 3.13 + numpy 2.5.3
theo `uv.lock`, đúng môi trường sinh mốc (biên bản v1.5 QĐ2). `.venv` 3.14.7 / 2.5.2 không
khớp tệp khoá: xanh ở đó không thay được lượt kiểm trên môi trường chuẩn.

**Vì sao đúng.** Đo 26/09: mã hiện tại + `PYTHONHASHSEED=0` → 8 lỗi, `test_5` xanh; bản vá
DEV-018 áp ở bản sao riêng + `PYTHONHASHSEED=0` → 212 test OK.

**Dấu hiệu nhận ra ngay:** chỉ `test_5` đỏ, thông báo là hai chuỗi hex float khác nhau. Sau
khi DEV-018 vào production, test 1–3 phải xanh; còn đỏ là lỗi thật.

---

### 7.13. Dựng `MANIFEST.csv` khi cây còn thay đổi chưa commit: mã băm không kiểm lại được từ git

**Triệu chứng.** Đối soát 26/09 (`history/archive/2026-09-26.md` mục 26.10): năm tệp (`.gitignore`, ba
tệp `docs/knowledge/`, `history/CHI_MUC.md`) có mã băm trong manifest không khớp bản nào trong
lịch sử git. Không còn cách nào biết manifest đã băm nội dung gì.

**Nguyên nhân.** `governance/generate_manifest.py` băm tệp trên đĩa, không băm blob trong git.
Lượt dựng 19/09 chạy lúc các tệp đó đang sửa dở. Nội dung được băm chỉ tồn tại trên đĩa lúc
ấy, rồi bị sửa tiếp trước khi commit.

**Cách sửa.** Chỉ dựng manifest khi `git status --short` rỗng. Dựng xong chạy
`governance/generate_manifest.py --check` phải khớp, rồi commit `MANIFEST.csv` và
`MANIFEST_PROVENANCE.json` thành một commit riêng, không gộp thay đổi khác.

**Vì sao đúng.** Cây sạch thì mỗi tệp trên đĩa trùng đúng một blob ở HEAD, nên ai cũng băm lại
được bằng `git show HEAD:<tệp>`.

**Dấu hiệu nhận ra ngay:** `--check` báo «đổi» ở một tệp mà `git log -- <tệp>` không có commit
nào sau commit chứa lượt dựng manifest.

---

### 7.14. Đếm dòng nhật ký tìm kiếm thành số truy vấn: báo thiếu 26 truy vấn không hề thiếu

**Triệu chứng.** PRISMA v1.2 ghi «arXiv còn 26 truy vấn chưa chạy xong» trong khi kế hoạch v0.4 chỉ có 15 truy vấn arXiv.

**Nguyên nhân.** `20260917_WP2_export_public_v0.4.py --resume` **ghi thêm** một dòng cho mỗi lượt thử, không sửa dòng cũ.
26 dòng `not_run_rate_limit` / `retrieval_failed` là lượt hỏng; sau đó truy vấn nào cũng có dòng `complete`.

**Cách sửa.** Gom theo `(database, query_id)` rồi hỏi «có lượt nào `complete` không», đừng đếm dòng theo `status`.

**Dấu hiệu nhận ra ngay:** số «thiếu» lớn hơn số truy vấn trong `query_plan.json`.

---
