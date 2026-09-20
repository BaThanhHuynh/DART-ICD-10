# Báo cáo Minh Hiền — 2026-09-19

- **Kỳ:** 17/09 → 19/09
- **Nộp muộn:** viết ngày 20/09. Trong đúng kỳ 17–19/09 tôi **không làm gì cho WP8** — nói
  thẳng, không giấu. Toàn bộ việc dưới đây làm ngày **20/09**, sau khi đọc nhận xét 19/09
  của Bá Thành, và được ghi vào kỳ này vì đó là việc kỳ này còn nợ.

## 1. Đã làm

| Việc | Nguồn yêu cầu | Sản phẩm |
|---|---|---|
| **DEV-015 — bỏ ngưỡng ghi cứng trong mã.** `analyze_pilot.py` đọc `governance/WP8_THRESHOLDS.json`, **dừng hẳn** khi tệp thiếu hoặc hỏng; hằng `THRESHOLDS` và `MARGIN` đã xoá | Nhận xét 19/09 §3 (1) | `experiments/analyze_pilot.py` (`load_thresholds`, `ThresholdsError`, cờ `--thresholds`) |
| **DEV-014 — bốn vế G3b, G5a, G5b, G1c đọc chỉ theo CI 95 %**, bỏ biên 8 điểm. Nhãn `POINT_ONLY` («quy tắc CI chưa khoá») đã xoá vì nay sai | Nhận xét 19/09 §3 (2) | `experiments/analyze_pilot.py` (`read_ci_only`, `CI_ONLY`) |
| **Test:** 181 → **207**, thêm ba nhóm: tệp ngưỡng thiếu/hỏng/sai cấu trúc, luật đọc CI ở cả ba kết cục, và **đối chiếu từng con số trong JSON với đúng dòng bảng §2** của tài liệu go/no-go | — | `tests/test_analyze_pilot.py` |
| **WP8_POWER v1.0** — tính lại độ mạnh dưới luật đọc mới; bốn kết luận mới KQ-9…KQ-12 | Nhận xét 19/09 §3 (3) | `file_nop/20260920_WP8_POWER_v1.0.md` · `du_lieu/20260920_WP8_power_v1.0.py` · `du_lieu/20260920_WP8_POWER_OUTPUT_v1.0.txt` |
| Chạy lại demo trên dữ liệu giả theo luật mới | — | `du_lieu/20260920_WP8_KET_QUA_PILOT_GIA_v0.3.txt` · `du_lieu/20260920_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.2.md` |
| Báo cáo kỳ 16/09 còn thiếu | Nhận xét 19/09 §3 (4) | `file_nop/BAOCAO_MinhHien_2026-09-16.md` |

## 2. Cách kiểm chứng

```bash
.venv/Scripts/python.exe -m unittest discover -s tests
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.2
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.2 --thresholds khong_co_tep.json
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260920_WP8_power_v1.0.py
```

Kết quả thật, dán từ output:

- **207 test pass**, 0 lỗi.
- **Mất tệp ngưỡng là dừng, mã thoát 1:** `DUNG PHAN TICH - khong co nguong da khoa
  (DEV-015)` … `khong co gia tri mac dinh nao duoc dung thay`. Tệp JSON hỏng cũng dừng, có
  nêu vị trí lỗi cú pháp.
- **Đọc theo CI đã đổi kết luận trên dữ liệu giả** — đúng chỗ DEV-014 nhắm tới:

  | Vế | Ước lượng | CI 95 % | Luật cũ (điểm) | Luật mới (CI) |
  |---|---|---|---|---|
  | G3b κ | 0,3909 | [0,310 ; 0,468] | không khớp | **vùng xám** |
  | G5b Spearman | 0,6232 | [0,242 ; 0,908] | không khớp | **vùng xám** |
  | G5a | 1/18 | [0,010 ; 0,258] | không khớp | không khớp |
  | G1c | 2/18 | [0,031 ; 0,328] | khớp | khớp |

- **Mutation check 5/5 bị bắt:** đọc «vùng xám» thành «khớp» · bỏ biên bao gồm của
  `at_most` · bỏ kiểm thứ tự đọc · bỏ kiểm cấm biên 8 điểm cho bốn vế · im lặng khi một
  ngưỡng không phải số. Test đỏ ở cả năm — tức là test thật sự bắt lỗi, không chỉ chạy qua.
- **Ngưỡng trong JSON khớp bảng §2 tài liệu go/no-go**: 12 con số, kiểm tự động trong
  `ThresholdsMatchTheLockedDocumentTests`.
- **Đường đọc trên dữ liệu giả không đổi**: vẫn `SUA PROTOCOL (dòng G3)`, vì G3a khớp độc
  lập với G3b.

## 3. Chưa làm được

| Việc | Vướng ở đâu |
|---|---|
| `governance/MANIFEST.csv` nay lệch hash với `experiments/analyze_pilot.py` và `tests/test_analyze_pilot.py` | `governance/` không thuộc quyền ghi của tôi. Hash mới ghi ở §6 để Bá Thành chạy lại `generate_manifest.py` |
| Câu chữ «🔴 Chưa xong» ở §1.1 và ô 🔴 §5 của `WP8_GO_NOGO_RULES_v1.0.md`, và dòng «CHUA XONG (viec cua Minh Hien)» trong `WP8_THRESHOLDS.json` | Cả hai tệp thuộc trưởng nhóm. Việc mã **đã xong**, câu chữ cần trưởng nhóm cập nhật |
| VH-6 `primary_code`, `out_of_codebook_flag`, `retest_primary_annotator` | Thuộc Văn Hoàng. Bá Thành xác nhận tôi không phải chờ ba thứ này để làm (1) và (2) — và tôi đã không chờ |
| Phiếu góp ý gửi Trí Tâm (vai đầu mối mới từ 19/09, DEV-020) | Chưa làm. Nguyên liệu Bá Thành đã gửi đủ ở §2 nhận xét; xem §6 |
| Việc chọn (a) hay (b) cho KQ-11 | Câu hỏi mới gửi Bá Thành, xem `20260920_WP8_POWER_v1.0.md` §7 |

## 4. Giả định đã dùng

- **Thứ tự đọc G3 → G6 → G4 → G5 → G2 → G1 là một phần của luật**, không phải cách trình
  bày. Mã nay **dừng** nếu `reading_order` trong JSON khác thứ tự nó đọc.
- **«Trung vị > c» ⟺ «hơn một nửa số ca có JSD > c»** — đây là đẳng thức, nên 0,50 trong
  hai vế G5a/G1c là hằng toán học, không phải ngưỡng. Ngưỡng 0,25 và 0,10 vẫn đọc từ JSON.
- **SE bootstrap trên dữ liệu thật cùng cỡ với trên dữ liệu giả** (giả định A6 của power
  v1.0). Đây là giả định duy nhất trong power v1.0 lấy từ dữ liệu giả; §4.3 nói rõ.
- **SE co theo 1/√n** khi ước lượng số ca cần thêm (A7). Chỉ dùng cho cột «cần bao nhiêu
  đơn vị», không dùng cho các bảng liệt kê vét cạn.

## 5. Kết quả âm / điều không như mong đợi

- **Luật CI làm G5b gần như không đọc được.** Ở `N_tr` = 18, G5b chỉ quyết được khi ρ thật
  < 0,167 hoặc > 0,833. Mọi giá trị đáng quan tâm về khoa học đều rơi vào vùng xám. Đây là
  cái giá của DEV-014, và nó **không chia đều**: G3b (κ đo trên 100 ca) vẫn quyết được vì
  κ kỳ vọng 0,4706 cách ngưỡng 0,35 tới 0,1206, trong khi cần tối thiểu 0,079.
- **G1c hẹp hơn tôi tưởng.** Ở `N_tr` = 18, «trung vị ≤ 0,10» chỉ khớp khi ≤ 4/18 ca vượt
  0,10. Tỷ lệ đuôi thật 0,30 — vẫn thoả tiêu chí — thì hai phần ba số lần cho ra vùng xám.
- **Một cái được, không phải cái mất:** G5a nay chỉ kích hoạt «HẠ `q_sup`» khi ≥ 14/18 ca
  vượt 0,25. Luật mới thận trọng **đúng chiều** — không hạ một target khoa học vì nhiễu của
  18 ca.
- **Tôi nợ hai kỳ báo cáo.** Không phải vì thiếu việc để báo mà vì tôi làm việc rồi không
  viết lại. Bá Thành phải nhắc mới có. Đã ghi vào sổ như một lỗi quy trình của tôi.

## 6. Đề xuất việc tiếp theo

1. **Bá Thành chạy lại `governance/generate_manifest.py`** — hoặc cho tôi biết cách khác —
   vì hai tệp của tôi đã đổi nội dung:

   | Tệp | Kích thước (byte) | SHA-256 |
   |---|---:|---|
   | `experiments/analyze_pilot.py` | 72909 | `8826e084f085c5e88d0ce45f3e07eb7fda148c87cecc1351d30d7c2b58c9e5c7` |
   | `tests/test_analyze_pilot.py` | 49606 | `027899e5bc7c110828364f2b32bbc4b704482b877dc8d8357d1b13d6ef943f08` |

   Số trên lấy tại bản nộp ngày 20/09; lấy lại bằng lệnh ở §6.1.

2. **Bá Thành quyết KQ-11** theo `20260920_WP8_POWER_v1.0.md` §7: nâng số ca test–retest
   lên ≈ 50 (cần một dòng deviation vì `retest_n` đang khoá ở 20), hay giữ 20 ca và ghi
   trước rằng G5b sẽ xám, xử theo hướng thận trọng hơn. **Phải quyết trước khi vòng 1 kết
   thúc**, vì danh sách test–retest sinh ngay sau đó.
3. **Cập nhật câu chữ** ở `WP8_GO_NOGO_RULES_v1.0.md` §1.1 / §5 và `WP8_THRESHOLDS.json`
   `_comment`: cả ba chỗ đang nói việc mã của tôi chưa xong.
4. **Văn Hoàng điền `retest_primary_annotator`** — `select_retest.py` từ chối chạy khi còn
   null, nên đây là điểm chặn cứng của `M13`.
5. **Phiếu góp ý gửi Trí Tâm** (vai đầu mối từ DEV-020): bốn quyết định (a)–(d) Bá Thành đã
   chốt, DEV-017, và năm việc Tâm còn nợ theo đúng thứ tự Bá Thành xếp. Tôi làm tiếp ngay
   sau báo cáo này.

### 6.1. Lệnh lấy lại hash

```bash
.venv/Scripts/python.exe -c "import hashlib,pathlib
for p in ('experiments/analyze_pilot.py','tests/test_analyze_pilot.py'):
    b = pathlib.Path(p).read_bytes(); print(len(b), hashlib.sha256(b).hexdigest(), p)"
```

Hash tính trên **byte thô** của tệp trong repo (repo dùng `eol=lf`). So trên bản checkout,
không so trên bản đã đổi kết thúc dòng — bài học ô 7 của lượt rà 15/09.

---

**Dữ liệu nộp kèm** (§4.1): SAP `20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` ·
`experiments/analyze_pilot.py` · kết quả chạy trên dữ liệu giả
`du_lieu/20260920_WP8_KET_QUA_PILOT_GIA_v0.3.txt` và khung báo cáo
`du_lieu/20260920_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.2.md` · output power
`du_lieu/20260920_WP8_POWER_OUTPUT_v1.0.txt`.
