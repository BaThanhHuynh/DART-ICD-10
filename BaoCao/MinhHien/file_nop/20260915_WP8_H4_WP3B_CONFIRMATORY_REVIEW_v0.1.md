# WP8 — H4: rà lưới 200 seed WP3B và trả lời F-01 (Minh Hiền)

- **Ngày:** 2026-09-15
- **Người rà:** Minh Hiền (Statistics, H4)
- **Đối tượng:** `results/wp3b_confirmatory_20260911/` và `BaoCao/TriTam/file_nop/20260912_WP3B_BASELINE_REPORT_v1.0.md`
  (commit `e16ecaa` của Trí Tâm)
- **Cách làm:** chỉ đọc. Script `du_lieu/20260915_WP8_h4_confirmatory_check_v0.1.py`, output
  `du_lieu/20260915_WP8_H4_CONFIRMATORY_CHECK_OUTPUT_v0.1.txt`. Tôi không sửa tệp nào của Trí Tâm
  và không ghi gì vào `governance/`.

## 1. Tóm tắt

| Việc | Kết quả |
|---|---|
| Checklist F4 (10 ô) trên lưới 200 seed — việc 6 Bá Thành giao | ✅ **10/10**. Mọi số kiểm được đều được tính lại độc lập, không đọc lại từ bảng |
| G2 qua hai lượt dữ liệu (of-record và lưới mới) | ✅ Cả hai lượt đều **2/12**, cùng hai ô `q_mismatch` → G2 **không khớp** ở cả hai. Biên an toàn rộng |
| DEV-012 (hash seed) — góc thống kê | Dữ liệu hai lượt khác nhau thật, nhưng **không phân loại dẫn tới quyết định nào đổi**. Có 1 verdict vượt ngưỡng hiệu ứng, không phải đầu vào G2 |
| F-01 — Trí Tâm nhờ chạy lại | ✅ Trên Python 3.10.6 lệch đúng **2 trường** `baseline_mean`, đúng như cơ chế `sum()` trước Python 3.12. **Xác nhận quy tắc ba tầng**, kèm một đề xuất |
| Mã của tôi — có cùng loại lỗi DEV-012 không | ⚠️ **Có, đã sửa**: `js_divergence` cộng số thực trong khi duyệt một `set` |
| Mã deviation cho VH-5 | Đính chính **DEV-012 → DEV-013** (DEV-012 đã thuộc Trí Tâm) |

---

## 2. Checklist F4 trên lưới 200 seed

| Ô | Kiểm gì | Kết quả |
|---|---|---|
| 1 | Mọi hiệu ứng có MCSE, tính lại độc lập bằng `math.fsum` | 0 dòng thiếu MCSE. Bảng primary: **672/672** giá trị (`mean_difference` và `mcse` của 336 dòng) khớp đúng chuỗi. Bảng bổ sung: 0/1 512 dòng lệch |
| 2 | Ghép cặp thật | `validate_runs` đạt; cả 12 ô dùng cùng một tập seed cho mọi phương pháp. MCSE ghép cặp chỉ bằng **0,016** lần SE không ghép cặp (trung vị, hncs–flat, kích thước tập) |
| 3 | Cùng mã nguồn, đi qua `build_family_sequence` | Cả 12 ô cùng một bộ source hash, và **11/11** tệp khớp byte với checkout. `build_family_sequence` nằm trong `families.py` và `simulation.py`. CP chỉ thay `calibration_mode` trên họ tập có sẵn (`lac`: `mc_cp`, `partial_max_cp`, `set_min_cp`) |
| 4 | γ đọc từ tệp khoá | 0/7 200 dòng `hncs` lệch γ khoá. `LOCKED_PARAMETERS.json` khớp byte với hash ghi trong preflight |
| 5 | Không percentile nào từ quá ít seed | Mọi dòng `n_paired = 200`. Nhãn là `supplementary_estimates_pending_scientific_review`, không phải `exploratory` |
| 6 | Chênh lệch đúng bằng 0 không bị gọi là «xấu đi» (DEV-005) | **119/336** dòng bằng 0 chính xác, tất cả `indistinguishable`. Bảng bổ sung **không** có cột verdict — đúng điều bản rà 11/09 §7 mục 3 yêu cầu |
| 7 | Có lưu dữ liệu thô | 12 khối × 3 800 dòng. Hash khớp `comparison_metadata.json` **chỉ khi đổi bản checkout sang CRLF** — xem §2.1 |
| 8 | Ngưỡng resolvability | 2,0 × MCSE và 5 %, không đổi |
| 9 | Đủ bậc tự do để đọc «2 × MCSE» | df = 199 → P(\|T\| < 2) = **0,9531** (khối smoke df = 1 chỉ cho 0,7048) |
| 10 | CP ngoài G2; bảng đặt cạnh nhau theo §4.3 | 0 dòng không-dual có vai trò G2. Bảng primary chỉ có 4 cặp `PAIRINGS`. **12/12** bảng side-by-side in cả `intersection_coverage` lẫn `missed_expert_mass` |

### 2.1. Ô 7: hash được ghi trên đĩa CRLF

Trí Tâm băm tệp trên đĩa Windows, nơi `csv` ghi xuống dòng kiểu CRLF, còn repo lưu LF. Vì vậy
hash trong `comparison_metadata.json` và `20260912_WP3B_VERIFICATION_v1.0.json` **không kiểm trực
tiếp được từ một bản checkout**. Nội dung thì giống hệt: 12/12 khối khớp khi đổi sang CRLF.

Đây không phải lỗi dữ liệu. Nhưng nó cho thấy vì sao cần tầng 2 trong chính quy tắc F-01 Tâm đề
xuất. **Đề xuất:** với mọi tệp sẽ commit, ghi hash **sau khi chuẩn hoá LF**.

Lúc đầu script của tôi báo ô này là «lệch 12/12», vì chỉ thử chiều về LF. Khi thử cả hai chiều thì
khớp. Đã sửa script, và bổ sung vào checklist của tôi.

---

## 3. G2 qua hai lượt dữ liệu

Hai lượt dùng cùng seed NumPy, nhưng dữ liệu khác nhau vì Python hash seed (DEV-012). Tâm đếm được
320 314 giá trị khác nhau. Như vậy đây là **một bản sao (replicate) có sẵn**, dùng được để thử độ
vững của G2.

| | of-record (hash seed không rõ) | Lưới mới (`PYTHONHASHSEED=0`) |
|---|---|---|
| Ô HNCS có lợi so với flat | **2/12**: `unbalanced_30/q_mismatch`, `unbalanced_40/q_mismatch` | **2/12**, đúng hai ô đó |
| G2 khớp | không | không |

**Bảng quyết định:** 5 giá trị khác nhau, nằm ở 2 ô. Ba giá trị là đầu vào của `_cell_decision`
(ô 40/overconfident_shift: kích thước, burden, precision), nhưng cả ba chỉ chuyển giữa `negligible`
và `indistinguishable`. Hai nhãn này đều không tính là tốt lên hay xấu đi, nên quyết định của ô
(`neutral`) không đổi.

**Bảng ghép cặp:** 9/336 verdict đổi.
- 8 thay đổi chỉ chuyển giữa hai nhóm «không có hiệu ứng».
- **1 thay đổi vượt ngưỡng hiệu ứng:** `unbalanced_40/overconfident_shift/hncs_minus_crsvp_r3/set_precision`
  đổi từ `negligible` sang `better`, mức thay đổi tương đối **4,98 % → 5,57 %**, tức nằm ngay hai
  bên ngưỡng 5 %. Metric này không phải đầu vào G2, và cột `hncs_vs_crsvp_r3` không đổi.
- Chênh lệch chuẩn hoá `z = (mới − cũ) / √(mcse_cũ² + mcse_mới²)`: |z| > 2 ở **0/228** dòng.
  Hai lượt chung seed NumPy nên không độc lập, và z tính theo cách này bị co lại. Vì vậy chỉ nên
  đọc là «không chênh lệch nào vượt nhiễu Monte Carlo», không phải một phép kiểm.

**Biên an toàn của hai ô có lợi** (bốn metric quyết định, `hncs_minus_flat`):

| Ô | Metric sát ngưỡng nhất | \|mean\| / MCSE (cũ → mới) | % thay đổi (cũ → mới) | Ngưỡng |
|---|---|---:|---:|---|
| 30/q_mismatch | `average_set_size` | 15,5 → 15,3 | −16,8 → −16,9 | 2 × MCSE và 5 % |
| 40/q_mismatch | `average_set_size` | 7,9 → 8,6 | −11,1 → −11,7 | 2 × MCSE và 5 % |

Ở cả hai lượt, cả bốn metric quyết định đều là `better`.

**Cách đọc:** G2 sát ranh ở **số ô** (2/12 đúng bằng ngưỡng), chứ không phải vì từng ô mong manh.
Hai ô có lợi vượt cả hai ngưỡng với biên rộng, qua hai lượt dữ liệu khác nhau. Như bản rà 11/09 §5
đã nêu, G2 chỉ còn có thể dịch nếu nhóm đổi `PAIRINGS` hoặc đổi lưới.

---

## 4. DEV-012 — góc thống kê cho buổi rà

Tâm đề nghị Bá Thành và tôi rà lỗi phụ thuộc hash seed. Phần của tôi là các số liệu ở §3. Đề xuất:

1. **Khác biệt dữ liệu là có thật, nhưng kết luận thì không đổi.** Mọi phân loại dẫn tới quyết định
   đều giống nhau ở hai lượt: `hncs_vs_flat` 12/12 ô, `hncs_vs_crsvp_r3` 12/12 ô. Không chênh lệch
   nào vượt 2 lần sai số gộp.
2. **Không có lý do thống kê để thay bảng of-record**, và cũng không có lý do để nghi kết luận WP3.
   Tôi đồng ý với Tâm: giữ of-record, và dùng lưới mới làm bằng chứng độ vững.
3. **Nếu sửa bộ sinh dữ liệu** (sắp thứ tự trước khi rút RNG) thì phải **chạy lại cả validation γ**,
   vì dữ liệu validation cũng sẽ đổi. Quyết định thuộc Bá Thành (DEV-012 đang chờ).
4. Tôi đã thêm vào checklist F4 của mình một ô: chạy lại với `PYTHONHASHSEED` khác, số **thô** phải
   trùng bit, hoặc phải giải thích được vì sao không trùng.

---

## 5. F-01 — trả lời đề nghị của Trí Tâm

Tâm nhờ ba việc: chạy cùng phép so trên runtime của tôi; đối chiếu commit, hash đầu vào và phiên
bản Python; xác nhận quy tắc ba tầng.

| | Trí Tâm (11/09) | Minh Hiền (15/09) |
|---|---|---|
| Python | 3.13.0 | **3.10.6** |
| Commit | `1bd2026` | `e16ecaa`. `git diff` giữa hai commit trên `decision_report.py`, `dart_icd_v2/` và `results/confirmatory/` **rỗng** |
| 12 tệp đầu vào | — | **12/12 khớp byte** với hash Tâm ghi |
| `decision_table.csv` — byte / LF / theo khoá | lệch / khớp / 0 | lệch / khớp / 0 |
| `paired_comparisons.csv` — byte / LF / theo khoá | lệch / khớp / 0 | lệch / **lệch** / **2 trường** |
| `sum()` / 200 (set_precision, flat_dual, 30/overconfident_shift) | 0,4633625 → 0,463363 | 0,46336249999999984 → **0,463362** |
| `math.fsum` / 200 | 0,4633625 | 0,4633625 → 0,463363 |

Hai trường lệch là `baseline_mean` của `hncs_minus_flat/set_precision` và
`crsvp_r3_minus_flat/set_precision` ở ô 30/overconfident_shift: of-record ghi 0.463363, bản chạy lại
ra 0.463362. Đây đúng là hai dòng tôi báo ngày 09/09.

**Kết luận:**

- **F-01 đã rõ cơ chế.** Trước Python 3.12, `sum()` cộng tuần tự; từ 3.12 trở đi thì cộng có bù sai
  số. Bản of-record khớp ở tầng LF với runtime ≥ 3.12, nên nhiều khả năng nó được sinh trên Python
  ≥ 3.12. Không chứng minh được, vì metadata cũ không ghi phiên bản (DEV-006).
- **Câu hỏi ngày 09/09 của tôi đã đặt sai.** Tôi hỏi «lượt chạy nào đã cộng theo thứ tự khác», trong
  khi câu đúng là «runtime nào». Không có lượt chạy nào sai.
- **Không trường dẫn tới quyết định nào đổi** (`mean_difference`, `mcse`, `verdict` đều khớp).
- **Tôi xác nhận quy tắc ba tầng** của Tâm: byte nguyên bản / byte sau chuẩn hoá LF / nội dung CSV
  theo khoá, báo cáo riêng từng tầng. **Đề xuất bổ sung:** ở bước đánh giá mức ảnh hưởng sau tầng 3,
  xếp mỗi khác biệt vào một trong hai nhóm — *trường dẫn tới quyết định* (`mean_difference`, `mcse`,
  `verdict`, `hncs_vs_*`) hoặc *trường mô tả*. F-01 thuộc nhóm thứ hai.
- **Việc của Bá Thành**, như Tâm đã nêu: ghi ngoại lệ tái lập cho artifact lịch sử, hoặc duyệt
  chuyển sang `math.fsum` ở một phiên bản mới. Nên ghi thêm phiên bản Python vào output của
  `decision_report.py`, như DEV-006 đã làm cho `run_metadata.json`.

---

## 6. Hai việc trong phần của tôi lộ ra nhờ bản cập nhật của Tâm

### 6.1. `analyze_pilot.py` không trùng bit giữa các hash seed — đã sửa

- **Triệu chứng:** chạy trên dữ liệu giả v0.2 với 6 hash seed, dãy JSD cho **5 digest khác nhau**,
  khác ở bit cuối. Báo cáo in ra vẫn giống hệt vì số được làm tròn 4 chữ số. Vì thế phép kiểm
  11/09 (chỉ so báo cáo) không phát hiện được.
- **Nguyên nhân:** `js_divergence` cộng số thực trong khi duyệt `set(p) | set(q)`. Đây là chỗ gặp
  nhau của F-01 (thứ tự cộng) và DEV-012 (thứ tự duyệt `set`).
- **Cách sửa:** duyệt theo `sorted(support)`. Sau khi sửa, cả 6/6 hash seed cho cùng digest của
  **toàn bộ** kết quả `analyse()`.
- **Test mới:** `HashSeedInvarianceTests` chạy 3 tiến trình với 3 hash seed. Đã thử bỏ `sorted` —
  test đỏ.
- **Ảnh hưởng:** không đổi con số in ra nào (bản khung demo và kết quả chạy trên dữ liệu giả vẫn
  trùng byte). SAP không đổi công thức nào. Chưa có dữ liệu thật nên không có rò rỉ.
- **Những phần khác đã kiểm:** dữ liệu giả, danh sách retest và khung báo cáo đều trùng byte qua 3
  hash seed.

### 6.2. Trùng mã DEV-012 — đính chính

Bản phản hồi 11/09 §4.2 soạn sẵn dòng deviation cho VH-5 với mã **DEV-012**. Ngày 12/09, Tâm đã
dùng DEV-012. Tôi đã sửa tại chỗ thành **DEV-013**, kèm ghi chú đính chính (đã kiểm trên mọi nhánh
ngày 15/09), và sửa chú thích cấu hình cho trỏ đúng mục 4.2.

Đây là lần thứ hai (lần đầu là DEV-008). **Bài học:** một mã soạn sẵn chỉ đúng tại lúc soạn. Từ nay
bản nháp của tôi sẽ ghi «DEV-xxx — mã trống kế tiếp khi dán».

---

## 7. Điều tôi không làm

- Không sửa dữ liệu, mã hay báo cáo của Trí Tâm. Không chạy lại lưới. Không ghi hay duyệt DEV-006,
  DEV-008, DEV-012. Không tái sinh MANIFEST (bản kiểm của Tâm liệt kê một số tệp của tôi là «added»
  — việc đó thuộc governance).
- Không kết luận «nghiệm thu khoa học» cho lưới mới. F4 10/10 là điều kiện **cần**, không phải đủ;
  nghiệm thu là quyết định của Bá Thành.
- Không tự gửi tin cho Tâm. Mục 5 là nội dung để chuyển cho Tâm.

## 8. Đề xuất việc tiếp theo

| Việc | Ai |
|---|---|
| Nghiệm thu khoa học lưới WP3B (DEV-008), căn cứ F4 10/10 và §3 | Bá Thành |
| DEV-012: giữ of-record; nếu sửa bộ sinh dữ liệu thì chạy lại validation γ | Bá Thành · Trí Tâm |
| F-01: ghi ngoại lệ tái lập hay chuyển sang `math.fsum` ở phiên bản mới; ghi phiên bản Python vào output `decision_report.py` | Bá Thành · Trí Tâm |
| Ghi hash sau chuẩn hoá LF cho mọi tệp sẽ commit | Trí Tâm |
| Checklist F4 thêm ô «hash seed» và ô «so hash theo ba tầng, thử cả hai chiều» | tôi — đã ghi vào sổ |
