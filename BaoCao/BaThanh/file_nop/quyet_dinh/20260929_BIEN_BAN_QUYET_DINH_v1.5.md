# Biên bản quyết định — v1.5

- **Ngày:** 2026-09-29
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Nối tiếp:** `20260926_BIEN_BAN_QUYET_DINH_v1.4.md`
- **Phạm vi:** bốn việc đang chặn Trí Tâm (phiếu góp ý tuần 03, việc 3.1 và 3.3) và Minh Hiền
  (QĐ1–4); bốn câu Minh Hiền hỏi trong báo cáo 26/09 §6 (QĐ5–8); các ô còn trống trong thư
  của Văn Hoàng (QĐ9); tệp docx 31/07 của Trí Tâm (QĐ10); ba câu của Văn Hoàng và thông tin
  hồ sơ WP6 (QĐ11–14).
- **Căn cứ:**
  - `20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ1, hai ghi chú
  - Phiếu góp ý tuần 03 Minh Hiền gửi Trí Tâm (25/09), việc 3.1 và 3.3 — tệp ngoài repo
  - `BaoCao/TriTam/du_lieu/20260922_DEV018_CANDIDATE_v0.1.patch`
  - `uv.lock` và `tests/fixtures/dev018_deterministic_baseline.json`
  - `BaoCao/MinhHien/file_nop/BAOCAO_MinhHien_2026-09-26.md` §3, §6
  - Commit `28a583a` (20/09, Minh Hiền)
  - `BaoCao/MinhHien/file_nop/20260920_WP8_POWER_v1.0.md` §7 — hai đường cho KQ-11
  - `BaoCao/VanHoang/file_nop/20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md` — hai thư
- **Cách làm:** trợ lý AI kiểm các dữ kiện trong phiên 29/09 và đề xuất phương án. Bá Thành
  chọn phương án cho QĐ1–10. QĐ11–14 do trợ lý AI quyết theo ủy quyền của Bá Thành trong
  phiên 29/09 («tự quyết định theo tiến độ dự án hiện tại»); lý do ghi ở từng mục.

> 🔴 **Vẫn chưa có một ca pilot nào.** Không quyết định nào dưới đây đụng tới α, δ, lưới γ,
> γ đã khoá, ngưỡng go/no-go hay kết quả of-record.

---

## Quyết định 1 — Bản vá DEV-018 bỏ giá trị mặc định `dataset_seed = 0`

**Chốt: bắt buộc.** Thay ghi chú 1 của v1.4 QĐ1 («nên cân nhắc»). Khớp việc 3.3 của phiếu.

**Lý do.** Mặc định 0 làm một chỗ gọi quên truyền seed lặng lẽ dùng một U cho mọi dataset. Đó
đúng là lỗi DEV-018. Bỏ mặc định thì quên truyền là Python báo lỗi ngay lúc gọi.

**Phạm vi bỏ mặc định:** mọi hàm đưa dataset seed xuống RNG của U:

- `build_case_sequences` — bản vá ứng viên thêm tham số này với `= 0` (dòng 7 của `.patch`).
- `run_method_on_cases` và `calibrate_case_sequences` trong `dart_icd_v2/simulation.py` — đã có
  sẵn `dataset_seed = 0` trước bản vá. Chỉ bỏ ở tầng dưới thì quên truyền ở tầng trên vẫn
  lặng lẽ ra 0.

**Hệ quả:**

- Bản áp vào production sẽ khác bản ứng viên đã ký. Hash sau vá sẽ không khớp hash
  `candidate` trong tệp `.json`. Chấp nhận khác biệt này với điều kiện PR nêu rõ diff so với
  bản ứng viên, và diff đó chỉ gồm việc bỏ `= 0` cùng các chỗ gọi phải truyền seed tường minh.
- Năm kiểm của `tests/test_randomized_u.py` vẫn phải xanh. PR kèm thêm một kiểm: gọi
  `build_case_sequences` thiếu `dataset_seed` phải báo lỗi.
- Test hiện có gọi các hàm trên mà không truyền seed thì sửa cho truyền tường minh, không đổi
  giá trị mong đợi.

---

## Quyết định 2 — Môi trường chuẩn cho kiểm trùng từng bit

**Chốt: Python 3.13 + numpy 2.5.3, chạy với `PYTHONHASHSEED=0`.**

**Lý do.**

- `uv.lock` chốt numpy theo phiên bản Python: 2.2.6 cho 3.10, 2.4.6 cho 3.11, 2.5.3 cho 3.12 trở
  lên. Chọn môi trường khớp tệp khoá thì ai cũng dựng lại được.
- Mốc `tests/fixtures/dev018_deterministic_baseline.json` ghi `python 3.13.0`, `numpy 2.5.3`,
  `PYTHONHASHSEED 0`. Đây đúng là môi trường sinh mốc.
- `.venv` trên máy Bá Thành là 3.14.7 / numpy 2.5.2, không khớp tệp khoá. Kiểm 5 xanh ở đó
  nhưng không dùng làm chuẩn.

**Hệ quả:**

- Kiểm 5 so với mốc đóng băng chỉ có giá trị trên môi trường chuẩn. Đỏ trên môi trường khác
  chưa phải là lỗi mã.
- Việc 3.1 của phiếu (kiểm 5 so bất biến trong cùng một tiến trình) vẫn giữ. Việc đó làm kiểm 5
  bớt phụ thuộc môi trường; hai việc không thay nhau.
- Mọi lượt chạy bổ sung DEV-018 ghi phiên bản Python, numpy và `PYTHONHASHSEED` vào
  `run_metadata` (phiếu, việc 3.3).
- Dựng môi trường chuẩn bên cạnh `.venv` hiện có:
  `UV_PROJECT_ENVIRONMENT=.venv313 uv sync --python 3.13`.

**Chưa kiểm:** chưa ai chạy toàn bộ bộ test trên 3.13 / 2.5.3 sau 26/09. Máy Bá Thành chưa có
Python 3.13.

---

## Quyết định 3 — Sửa hai câu trạng thái cũ về WP8

**Chốt: sửa.** Đã sửa trong phiên 29/09:

- `governance/WP8_THRESHOLDS.json`, `_comment`: câu «CHUA XONG … chua doc tep nay; va chua co
  test» đổi thành «DA XONG 2026-09-20».
- `WP8_GO_NOGO_RULES_v1.0.md`, câu cuối §1.1: «🔴 Chưa xong … lệch nhau ở đúng bốn vế đó» đổi
  thành «✅ Đã xong 20/09». Dòng ký của trưởng nhóm ghi thêm lần sửa này.

**Căn cứ.** Commit `28a583a` (20/09, Minh Hiền) thêm cả ba thứ mà hai câu cũ nói là chưa có:
`load_thresholds()` đọc tệp ngưỡng, `CI_ONLY_CLAUSES` đọc bốn vế theo khoảng tin cậy, và lớp
test `ThresholdsMatchTheLockedDocumentTests` kiểm tệp ngưỡng khớp bảng 2.

**Không cần dòng sai lệch.** Không ngưỡng nào đổi, không quy tắc đọc nào đổi. Luật DEV-015 chỉ
áp khi đổi một ngưỡng.

---

## Quyết định 4 — `--retest-list` bắt buộc khi chạy trên dữ liệu thật

**Chốt: bắt buộc.** Theo đề xuất của Minh Hiền, báo cáo 26/09 §6 mục 2.

**Lý do.** Danh sách test–retest M13 chỉ chống được việc chọn ca bằng tay khi không ai bỏ qua
được bước đối chiếu.

**Hệ quả:**

- Minh Hiền cài: chạy `analyze_pilot.py` trên dữ liệu thật mà thiếu `--retest-list` thì dừng.
  Dữ liệu giả vẫn chạy được khi thiếu, như hiện nay. Cách phân biệt hai loại dữ liệu do Minh
  Hiền chọn và nêu trong PR.
- Đây là đổi cách chạy đã khoá. PR kèm một dòng sai lệch mới trong
  `governance/DEVIATION_LOG.csv`, cùng commit với mã; Bá Thành duyệt.

---

## Quyết định 5 — KQ-11: giữ 20 ca test–retest

**Chốt: đường (b)** ở `20260920_WP8_POWER_v1.0.md` §7.

**Lý do.** Ba bác sĩ còn chưa mời được. Thêm 30 ca gán lại cho một bác sĩ chính làm lời mời
nặng hơn, trong khi mục đích của pilot là đo tính khả thi.

**Hệ quả:**

- G5b (Spearman) được chấp nhận trước là sẽ rơi vùng xám. Khi đó quyết theo hướng thận trọng
  hơn: giữ `q_sup` làm phân tích phụ cho tới khi có bằng chứng ổn định.
- `retest_n` giữ 20, nên không cần dòng sai lệch (power §7).
- Quyết trước khi vòng 1 bắt đầu, đúng yêu cầu của power §7: quyết sau khi thấy JSD là rò rỉ.

---

## Quyết định 6 — Ghi DEV-022 cho việc đổi nhãn debrief

**Chốt: ghi.** Đã thêm `DEV-022` vào `governance/DEVIATION_LOG.csv`: nhãn M09 đổi từ
`genuine_clinical` (schema v0.1) sang `substantive_clinical_disagreement` (workbook v1.2). Mã
đã sửa ngày 26/09 (commit `d0cfee6`). Không con số đã khoá nào đổi; ghi sổ vì từ vựng của
schema đã khoá thay đổi, cùng cách làm với DEV-021.

---

## Quyết định 7 — Panel mở rộng: giữ Q1

**Chốt: giữ Q1** như đã chốt ngày 10/09. `M02` chỉ tính Fleiss κ trên ba bác sĩ cố định
D01–D03. D04–D07 không vào `M02`.

Đã sửa hai câu «chưa chốt» cho khớp: ghi chú dòng D04 trong
`20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv` và bảng «Còn chờ ai cái gì» của protocol v1.2. Mã
phân tích đã đúng, không phải sửa.

---

## Quyết định 8 — Duyệt định nghĩa `q_vote`

**Chốt: duyệt** như Minh Hiền đề xuất (báo cáo 26/09 §6 mục 3):
`q_vote(i)(c) = |{r : y(i,r) = c}| / R_i` trên phiếu vòng 1; `INSUFFICIENT` là một nhãn; phiếu
không có mã chính (VH-6) không tính; entropy log₂. Chỉ số mô tả, không vào quyết định go/no-go
nào. Minh Hiền cài kèm test, trong một commit riêng.

---

## Quyết định 9 — Điền thư mời bác sĩ và thư hội đồng

**Chốt:** đã điền vào `BaoCao/VanHoang/file_nop/20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md`:

| Ô | Giá trị |
|---|---|
| Trần thời gian, 20 ca đào tạo | 3 giờ vòng 1 (khoảng 9 phút mỗi ca), 2 giờ vòng 2 |
| Khoảng ngày cho buổi thử | 06/10 – 17/10/2026 |
| Hạn hội đồng cho ý kiến sổ mã | 10/10/2026 |
| Người gửi cả hai thư | Bá Thành, trưởng nhóm |

Số điện thoại và email của người gửi điền lúc gửi, không lưu vào repo. Thư chưa gửi.

---

## Quyết định 10 — Tệp docx 31/07 của Trí Tâm

**Chốt: cho khôi phục.** Trả lời việc 3.8 phiếu tuần 03. Trí Tâm đưa tệp (blob `894ab6c`, đã
xoá ở `2b14e23`) về đúng vị trí cũ, trong cùng PR khôi phục năm báo cáo và
`20260918_WP2_DELEGATED_AUTHOR_INPUT_v0.1.json`.

---

## Quyết định 11 — Sổ mã gửi bác sĩ cho buổi thử

**Chốt:** gửi `BaoCao/VanHoang/du_lieu/20260929_WP5_SO_MA_CHO_BAC_SI_v1.0.csv` — 23 mã, 9 cột định
nghĩa lấy nguyên từ v0.3: `current_code`, `current_name_vi`, `chapter_block`, `clinical_scope`,
`inclusion_notes`, `conditional_notes`, `contradiction_notes`, `confusable_codes`, `taxonomy_mapping`.
Protocol v1.2 mục 1 đã trỏ sang tệp này.

**Lý do.**

- v0.2 (protocol ghi lúc 21/09) chỉ có tên mã, không có phạm vi, tiêu chí nhận, ghi chú loại trừ.
  Thiếu những thứ đó thì bất đồng đo được là do thiếu định nghĩa, không phải do bác sĩ.
- Không gửi v0.4 hay đủ cột v0.3: cột đề xuất shortlist, số liệu bất đồng và 7 cột rà do AI dễ
  dẫn dắt bác sĩ, trong khi buổi thử cần ba người gán độc lập.

**Lưu ý:** phần định nghĩa vẫn là bản nháp do trợ lý AI soạn, chưa bác sĩ duyệt. Bất đồng do định
nghĩa sai ghi `taxonomy_error` ở buổi trao đổi sau vòng 1 — đó chính là việc buổi thử cần tìm ra.

---

## Quyết định 12 — Người giữ bảng ghép mã ẩn danh với tên thật

**Chốt: Bá Thành giữ (đọc và ghi), Văn Hoàng chỉ đọc.** Theo hồ sơ WP6 mục 3 (dòng «Bảng ánh xạ
ID bác sĩ ↔ danh tính») và mục 5 (trưởng nhóm xoá bảng khi hết nghĩa vụ liên hệ). Bảng nằm ngoài
repo. Đã sửa protocol v1.2 mục 9 (trước ghi Văn Hoàng giữ) và thư mời (trước ghi «chủ nhiệm
nghiên cứu») cho khớp.

---

## Quyết định 13 — Người phân xử `ADJ01`

**Chốt:** `ADJ01` là một bác sĩ độc lập thứ tư — không thuộc D01–D03, không thuộc nhóm nghiên
cứu — phải có trước pilot 100 ca. Bá Thành mời, có thể nhờ hội đồng giới thiệu.

**Buổi thử 20 ca không phải chờ `ADJ01`:** buổi trao đổi sau vòng 1 chỉ phân loại nguyên nhân bất
đồng, không tạo nhãn cuối; `adjudication.csv` để trống.

**Lý do.** Phân xử nhãn lâm sàng cần chuyên môn lâm sàng; người trong nhóm không phân xử nhãn
của bác sĩ. Hồ sơ WP6 cho người phân xử quyền ghi riêng bảng phân xử.

---

## Quyết định 14 — Thông tin hồ sơ WP6 và tài khoản `hateyou2k7-cell`

**Danh sách người truy cập** (hồ sơ WP6 mục 3), theo vai đã có trong bảng phân quyền:

| Người | Vai trong bảng phân quyền | Cấp quyền | Thu hồi |
|---|---|---|---|
| Bá Thành | Trưởng nhóm | Ngày cổng WP6 mở | Khi nộp bài (WP11) hoặc khi rời nhóm |
| Văn Hoàng | Data + QC | Ngày cổng WP6 mở | Như trên |
| Minh Hiền | Statistics | Ngày cổng WP6 mở | Như trên |
| Trí Tâm | Algorithm — chỉ nhận `pilot_v1.0` sau khi khoá | Ngày khoá `pilot_v1.0` | Như trên |
| D01–D03, `ADJ01` | Bác sĩ, người phân xử | Ngày ký cam kết mục 4 | Khi xong vòng của mình |

**Người phân xử:** `ADJ01` theo QĐ13.

**Còn phải lấy từ đơn vị, trợ lý không điền thay:** tên đơn vị chủ trì, tên hội đồng đạo đức,
số năm lưu trữ sau công bố, nơi lưu trữ có kiểm soát truy cập. Số văn bản cổng WP6 chỉ có sau khi
hội đồng đạo đức xác nhận bằng văn bản.

**Tài khoản `hateyou2k7-cell`** (commit `3708990`, 19/09, «Add files via upload») là tài khoản
GitHub của Văn Hoàng — Bá Thành xác nhận 29/09. Trả lời mục 3.5 của
`BaoCao/BaThanh/du_lieu/20260926_TONGHOP_DOI_SOAT_MANIFEST_v0.1.md`.

---

## Còn chưa quyết

- Bốn thông tin của đơn vị cho hồ sơ WP6 (QĐ14).
- Bác sĩ nào làm `ADJ01` (QĐ13).

## Việc tiếp theo

- **Bá Thành:** gửi hai thư sau khi thêm liên hệ; gửi tệp hướng dẫn cho Minh Hiền và Văn Hoàng,
  còn Trí Tâm nhận biên bản này qua Minh Hiền (DEV-020); lấy bốn thông tin của đơn vị; mời `ADJ01`.
- **Minh Hiền:** cập nhật phiếu tuần 03 của Trí Tâm theo QĐ1 và các ý bổ trợ ở mục 4 tệp
  `20260929_GUI_MINH_HIEN_v1.0.docx`, chuyển biên bản này cho Trí Tâm; cài QĐ4 và QĐ8; ghi cách xử G5b của QĐ5
  vào khung báo cáo pilot.
- **Trí Tâm:** PR áp DEV-018 theo QĐ1, kiểm trên môi trường QĐ2; PR khôi phục theo QĐ10.
- **Văn Hoàng:** khi bác sĩ nhận lời, cấp mã D01–D03 và gửi bộ tài liệu, trong đó sổ mã theo
  QĐ11; điều phối buổi thử 06/10–17/10; điền hồ sơ WP6 v0.3 theo QĐ14.
