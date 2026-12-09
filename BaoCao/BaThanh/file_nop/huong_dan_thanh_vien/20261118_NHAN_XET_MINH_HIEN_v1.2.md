# Hướng dẫn việc tiếp theo — Minh Hiền · v1.2

- **Ngày:** 2026-11-18 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ10, QĐ12, QĐ12b.
- **Thay v1.1.** Việc và hạn giữ nguyên. Bản này chỉ viết lại cho dễ làm: mỗi việc có «để làm gì», các bước, điều
  kiện đạt và chỗ nộp. Số việc đánh theo thứ tự nên làm; cột «v1.1» trong bảng cho biết số cũ.

## Tóm tắt 30 giây

- **Gấp nhất (19/11):** rà hình thức guideline v2.2. Trí Tâm đang chờ em xong việc này để bắt đầu đọc kép B1.
- **Việc chính (23/11):** sửa `experiments/analyze_pilot.py` cho 8 test đang đỏ chuyển xanh (DEV-056). Xong thì ghi
  ngày vào DEVIATION_LOG và ký WP8 v1.1.
- **Sau đó:** viết D09 (26/11); đọc kép B1 khi có lịch.
- **Không đổi ngưỡng nào, không đổi nội dung quy tắc nào.**

| # | Việc | v1.1 | Hạn | Đạt khi |
|---|---|---|---|---|
| 1 | Rà hình thức guideline v2.2 | 1 | **19/11** | Dòng 51 có tên em, ngày, PASS/FAIL |
| 2 | Sửa `analyze_pilot.py` theo DEV-056 | 2 | 23/11 | 8 test đỏ thành xanh; bộ test repo vẫn xanh |
| 3 | Ghi ngày `applied_on` cho DEV-056 | 3 | 23/11 | Một commit gồm mã + test + DEVIATION_LOG |
| 4 | Ký WP8 v1.1 | 4 | 23/11 | Hàng «Minh Hiền» có ngày |
| 5 | Viết D09 | 5 | 26/11 | Có tệp, có commit và lệnh chạy |
| 6 | Đọc kép B1 (người đọc B) | 6 | theo lịch B1 | Phiếu khoá SHA-256 trước khi so |

## Trước khi bắt đầu (5 phút)

1. Kéo bản mới nhất về: `git pull`.
2. Kiểm ba thứ đã có trong bản của em:

```bash
ls BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

```bash
grep -c "DEV-056" governance/DEVIATION_LOG.csv
```

3. Lệnh 1 phải liệt kê đủ hai tệp. Lệnh 2 phải ra `1`. Thiếu tệp hoặc ra `0` nghĩa là Bá Thành chưa đẩy bản mới lên:
   **dừng, nhắn Bá Thành**, đừng làm trên bản cũ.

## Việc 1 — Rà hình thức guideline v2.2 · hạn 19/11

**Để làm gì:** để hai người đọc B1 hiểu mỗi quy tắc theo cùng một nghĩa. Em là người rà độc lập, không phải người viết.

**Làm thế nào:**

1. Mở `BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md`. Đọc mục «Quy tắc đã chốt 16/11/2026»
   (khoảng dòng 35). Mục này trả lời ba câu Trí Tâm hỏi ngày 09/11.
2. Với từng quy tắc, tự hỏi: hai người đọc khác nhau có thể hiểu khác nhau không? Câu nào đọc được hai nghĩa thì
   chép lại nguyên câu.
3. Mở bảng mã `BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv`. Bảng chỉ có sáu mã: E01, E02, U01, U02,
   U03, U04. Mọi mã xuất hiện trong ví dụ của guideline phải nằm trong sáu mã này.
4. Kiểm guideline không còn trỏ bảng mã cũ:

```bash
grep -n "MA_LY_DO" BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md
```

   Lệnh phải không in ra dòng nào.
5. **Không sửa nội dung quy tắc.** Thấy sai thì ghi lại, không tự sửa.
6. Ở dòng 51, đoạn «PENDING Hiền rà hình thức trước khi phát phiếu B1» thay bằng một trong hai câu:
   - `Minh Hiền rà hình thức ngày 19/11/2026: PASS.`
   - `Minh Hiền rà hình thức ngày 19/11/2026: FAIL — <chỗ sai, số dòng>.`

**Nghiệm thu — đạt khi:**

- ☐ Dòng 51 có tên em, ngày, PASS hoặc FAIL. FAIL thì có số dòng và chỗ sai.
- ☐ Lệnh `grep -n "MA_LY_DO"` không ra dòng nào.
- ☐ Mọi mã trong ví dụ đều thuộc E01, E02, U01–U04.
- ☐ `git diff` của tệp guideline chỉ đổi đúng dòng 51.

**Nộp:** lưu tệp, đẩy lên repo. Nhắn Bá Thành và Trí Tâm một dòng: «Guideline v2.2: PASS» (hoặc FAIL + chỗ sai).

## Việc 2 — Sửa `analyze_pilot.py` theo DEV-056 · hạn 23/11

**Để làm gì:** khi dữ liệu pilot thiếu hoặc sai, script phải **dừng và báo lỗi**. Hiện nay nó lặng lẽ tính tiếp
và ra số sai. Báo cáo logic của em ngày 12/11 đã chỉ ra năm chỗ (a)–(e); DEV-056 giao em sửa.

**Làm thế nào:**

1. Chạy logic test, ghi lại danh sách FAIL:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20261112_WP8_logic_test_v1.0.py
```

   Hôm nay (18/11) lệnh này cho 29 test: **8 FAIL**, 2 skip.
2. Sửa lần lượt từng chỗ dưới đây. Sửa xong chỗ nào thì chạy lại lệnh ở bước 1, thấy test của chỗ đó chuyển PASS rồi
   mới sang chỗ tiếp.

| Chỗ | Sửa gì | Ở đâu | Test phải chuyển PASS |
|---|---|---|---|
| (c) | Mã trong `plausibility` hoặc `primary_code` không có trong cột `current_code` của sổ mã `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv` thì báo lỗi. Thông báo phải chứa chữ `so ma` (không dấu) hoặc `codebook`. | `validate(tables, config)`, dòng 508 | `test_m01_ma_ngoai_so`, `test_m09_ma_ngoai_so`, `test_m10_ma_ngoai_so`, `test_m13_ma_ngoai_so` |
| (c) tiếp | Xoá docstring «not locked yet» (sổ mã đã khoá từ 16/10). Sửa `make_fake_pilot.py` để chỉ sinh mã có trong sổ, bỏ mã `YY*`/`ZZ*`. | `analyze_pilot.py` dòng 529; `experiments/make_fake_pilot.py` dòng 46 | (dữ liệu giả không còn bị chặn bởi (c)) |
| (a) | Ca bất đồng mà thiếu dòng debrief thì `analyse()` raise `ap.SchemaError`. | `analyze_pilot.py` | `test_m01_ca_thieu_debrief`, `test_m09_toan_bo_thieu_debrief` |
| (b) | Ca thiếu dòng phân xử thì dừng, không để số ca (mẫu số) tự co lại. | `analyze_pilot.py` | `test_m09_ca_thieu_phan_xu` |
| (d) | G1 không đọc được thì `decision_path` dừng ở G1, không đi tiếp sang G2. | `decision_path`, dòng 1310 | `test_g2_khi_chua_co_g1` |
| (e) | In cả hai mẫu số của M09 (Q-D). | `OOC_DENOMINATORS`, dòng 204 | chưa có test — **em viết thêm một test** trong `tests/test_analyze_pilot.py`, thấy nó FAIL rồi mới sửa |

3. Chạy cả bộ test của repo:

```bash
PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m unittest discover -s tests
```

   Hôm nay lệnh này cho 266 OK, 1 skip. Sau khi sửa: số OK bằng hoặc lớn hơn (cộng test mới của (e)), **không có
   FAIL, không có ERROR**.

**Nghiệm thu — đạt khi:**

- ☐ Logic test: 0 FAIL. Tám test ở bảng trên đều PASS.
- ☐ Bộ test repo: không FAIL, không ERROR.
- ☐ Có một test mới cho (e), và em đã thấy nó FAIL trước khi sửa.
- ☐ Không đổi ngưỡng nào trong `governance/WP8_THRESHOLDS.json` (`git diff` tệp này rỗng).
- ☐ `make_fake_pilot.py` không còn sinh mã `YY*`/`ZZ*`.

**Nộp:** cùng commit với việc 3.

## Việc 3 — Ghi ngày áp dụng DEV-056 · cùng việc 2

**Để làm gì:** để ai đọc nhật ký sai lệch cũng biết DEV-056 đã làm xong ngày nào và ở commit nào.

**Làm thế nào:**

1. Mở `governance/DEVIATION_LOG.csv`, tìm dòng DEV-056.
2. Điền ngày làm xong (dạng `2026-11-23`) vào cột `applied_on`. **Không sửa cột `impact`** và các cột khác.
3. Nếu khi làm em thấy phải đổi hướng so với DEV-056, đừng sửa dòng cũ: nhắn Bá Thành để thêm dòng DEV mới.
4. Commit một lần gồm cả: `experiments/analyze_pilot.py`, `experiments/make_fake_pilot.py`,
   `tests/test_analyze_pilot.py`, `governance/DEVIATION_LOG.csv`. Gợi ý lời commit:
   `fix(wp8): apply DEV-056 validation gates in analyze_pilot`.

**Nghiệm thu — đạt khi:**

- ☐ `git diff governance/DEVIATION_LOG.csv` chỉ đổi ô `applied_on` của DEV-056.
- ☐ Mã, test và DEVIATION_LOG nằm trong **một** commit.

**Nộp:** đẩy commit lên, nhắn Bá Thành mã commit (`git rev-parse --short HEAD`).

## Việc 4 — Ký WP8 v1.1 · hạn 23/11 (sau việc 2)

**Để làm gì:** luật go/no-go (quyết định dừng hay đi tiếp sau pilot) cần người phụ trách thống kê xác nhận trước
khi có dữ liệu thật.

**Làm thế nào:**

1. Mở `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md`.
2. Đọc §2 (thuật toán quyết định) và bốn ca biên Q-A, Q-B, Q-C, Q-D. Đối chiếu với câu em hỏi trong báo cáo logic
   ngày 12/11: lời văn có đúng ý em không?
3. Đến §5 (dòng 178), hàng «Statistics | Minh Hiền» (dòng 185):
   - Đồng ý: thay «*(chờ v1.1)*» bằng ngày ký, cột ghi chú ghi «Đồng ý v1.1».
   - Không đồng ý: để trống ô ngày, cột ghi chú ghi lý do và số mục.

**Nghiệm thu — đạt khi:**

- ☐ Hàng «Minh Hiền» có ngày ký, hoặc có lý do không ký kèm số mục.

**Nộp:** đẩy tệp lên, nhắn Bá Thành.

## Việc 5 — Viết D09 · hạn 26/11

**Để làm gì:** gom một chỗ bằng chứng rằng script phân tích pilot đã được kiểm trước khi có dữ liệu thật.

**Làm thế nào:** tạo `BaoCao/MinhHien/file_nop/<YYYYMMDD>_WP8_PREPILOT_VALIDATION_v1.0.md` gồm năm mục ngắn:

1. Đã kiểm gì: tóm tắt báo cáo logic `20261112_WP8_LOGIC_TEST_REPORT_v1.0.md` (dẫn tên tệp, không chép lại).
2. Đã sửa gì: DEV-055 (G1b đọc trên CI bootstrap theo ca) và DEV-056 (năm chỗ (a)–(e) ở việc 2).
3. Kết quả: hai lệnh ở việc 2 và dòng kết quả cuối của mỗi lệnh (số OK / FAIL / skip).
4. Commit đã chạy: `git rev-parse HEAD`.
5. Còn mở: ca biên hay rủi ro nào em thấy chưa được kiểm.

**Nghiệm thu — đạt khi:**

- ☐ Có tệp, đúng tên.
- ☐ Có commit hash và hai lệnh kèm kết quả thật.
- ☐ Không có câu cấm (xem mục «Không được làm»).

**Nộp:** đẩy tệp lên, nhắn Bá Thành.

## Việc 6 — Đọc kép B1, người đọc B · theo lịch B1

**Để làm gì:** đo xem hai người đọc độc lập có sàng lọc bài giống nhau không; kết quả này kiểm guideline v2.2.

**Làm thế nào:**

1. Chờ Bá Thành phát danh sách bài B1 (30 bài của lượt 13/10 cộng tối đa 20 bài mới từ registry v2.2).
2. Đọc **một mình**. Không xem phiếu của Trí Tâm (người đọc A), không trao đổi bài nào cho tới khi cả hai đã khoá
   phiếu.
3. Mỗi bài ghi include hoặc exclude. Exclude thì ghi đúng một mã trong bảng `MA_LOAI_E v1.0` (E01, E02, U01–U04).
   Bài survey liên quan: ghi include, kèm `[survey]` và định danh bài gốc.
4. Đọc xong: tính SHA-256 của phiếu và gửi mã cho Bá Thành **trước** buổi so:

```bash
sha256sum <tệp phiếu của em>
```

5. Sau khi gửi mã thì không sửa phiếu nữa. Cần sửa thì tạo tệp mới, phiên bản mới.

**Nghiệm thu — đạt khi:**

- ☐ Mọi bài có quyết định; mọi exclude có một mã trong bảng.
- ☐ Bá Thành nhận mã SHA-256 trước buổi so.
- ☐ SHA-256 của phiếu lúc so trùng mã đã gửi.

**Nộp:** tệp phiếu trong `BaoCao/MinhHien/du_lieu/` (tên theo `YYYYMMDD_WP2_B1_PHIEU_DOC_B_v1.0.<ext>`) và mã
SHA-256 qua Zalo.

## Không được làm

- Không đổi ngưỡng. Ngưỡng chỉ nằm ở `governance/WP8_THRESHOLDS.json`; muốn đổi phải có Bá Thành và dòng DEV mới.
- Không đổi nội dung quy tắc trong guideline v2.2.
- Không sửa cột `impact` của bất kỳ dòng nào trong `DEVIATION_LOG.csv`.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng chữ «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn Bá Thành qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá
30 phút ở một bước thì nhắn ngay, đừng đoán.

## Từ khó

| Từ | Nghĩa |
|---|---|
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| `applied_on` | Cột ghi ngày thay đổi đã thực sự làm xong. |
| `impact` | Cột ghi ảnh hưởng của thay đổi. Đóng băng lúc duyệt: không ai được sửa. |
| PASS / FAIL / skip | Test đạt / không đạt / bỏ qua có chủ ý. |
| `SchemaError` | Lỗi `analyze_pilot.py` ném ra khi dữ liệu vào sai khuôn. |
| Sổ mã (codebook) | 15 mã kiểu ICD tổng hợp được phép dùng trong pilot (`WP4_CODEBOOK_v1.1.csv`). |
| Mẫu số | Số ca dùng để chia khi tính tỉ lệ. Mẫu số tự co lại thì tỉ lệ đẹp giả. |
| SHA-256 | Dấu vân tay của tệp. Đổi một ký tự là ra mã khác, nên dùng để chứng minh tệp không bị sửa. |
| go/no-go | Quyết định đi tiếp hay dừng sau pilot, theo ngưỡng đã khoá trước. |
