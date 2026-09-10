# H4 — Rà soát thống kê WP3-bổ sung: checklist 8 ô (v0.1)

- **Ngày:** 2026-09-09
- **Người rà:** Minh Hiền (Statistics)
- **Nhiệm vụ:** H4 trong `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.5
- **Đối tượng rà:** ⚠️ **khối of-record hiện có**, không phải khối mới của Trí Tâm

> ## Phạm vi — đọc trước
>
> Nhiệm vụ H4 là rà soát **WP3-bổ sung của Trí Tâm**. Tính tới hôm nay, `BaoCao/TriTam/`
> mới có `20260909_WP3B_BASELINE_AUDIT_v0.1.md` — **mức audit, chưa có mã baseline, chưa có
> khối kết quả mới**. `results/` không có thư mục nào ngoài các khối đã tồn tại từ WP3.
>
> Nên tôi chạy 8 ô checklist trên **khối of-record `results/confirmatory/`**. Lý do không
> phải để lấp chỗ trống: khối đó là **bản đối chiếu** mà mọi khối mới phải khớp. Biết nó
> đạt cả 8 ô thì khi khối mới về, mọi sai lệch đều quy được về phần mới chứ không phải nền cũ.

---

## 1. Kết quả — 8/8 ô đạt

| # | Ô kiểm | Kết quả | Bằng chứng |
|---|---|---|---|
| **1** | Mọi hiệu ứng có **MCSE** | ✅ | 336/336 dòng có `mcse`, **0 dòng trống** |
| **2** | So sánh **thật sự ghép cặp** | ✅ | Mọi (ô × phương pháp) chạy trên **đúng 200 seed**, tập seed đồng nhất |
| **3** | Baseline đi qua `build_family_sequence` | ✅ (nền cũ) | 5 họ `flat` · `hncs` · `crsvp` · `aps` · `raps` đều đăng ký trong `dart_icd_v2/families.py:78–90`; đường duy nhất vào là `simulation.py:312` |
| **4** | γ **đọc từ** `LOCKED_PARAMETERS.json` | ✅ | `experiments/make_confirmatory_configs.py:59` đọc; `select_gamma.py:69` ghi. Không có đường nào khác |
| **5** | Không percentile/verdict nào từ quá ít seed | ✅ | **336/336 dòng `n_paired = 200`**, không có giá trị nào khác |
| **6** | Chênh lệch **đúng bằng 0** xếp `neutral` | ✅ | **109 dòng** có `mean_difference = 0.0` chính xác → **109/109 xếp `indistinguishable`**, **0 dòng** xếp `worse` |
| **7** | Raw run-level được lưu | ✅ | 12/12 khối có `simulation_v2_runs.csv`, tổng 14 MB |
| **8** | Ngưỡng resolvability là bội số MCSE nào | ✅ ghi nhận | `SIGNIFICANCE_MCSE_MULTIPLE = 2.0` · `RELATIVE_THRESHOLD = 0.05` (`decision_report.py:48–49`) |

---

## 2. Điều đáng chú ý nhất — ô 6

**109 trên 336 dòng — 32,4 % — có chênh lệch đúng bằng 0.**

Con số này làm cho bẫy **B3 / DEV-005** nghiêm trọng hơn hẳn so với cách nó được mô tả
trong sổ tay. Bản mô tả gốc nói lỗi «lật một ô từ neutral thành harmful». Nhưng nếu bản vá
chưa có, lỗi đó sẽ chạm tới **gần một phần ba toàn bộ bảng so sánh** — không phải một ô.

Đã kiểm: cả 109 dòng hiện xếp `indistinguishable`, không dòng nào `worse`. **Bản vá đang
giữ.**

🔴 **Hệ quả cho khối mới của Trí Tâm:** ba nhóm baseline sắp cài (set-valued target ·
ambiguous ground truth · risk ablation) nhiều khả năng cũng sinh ra một tỷ lệ lớn chênh
lệch đúng bằng 0, đặc biệt ở các chỉ số như `whole_label_rate` vốn bằng 0 ở mọi seed trong
điều kiện dễ. Ô 6 vì thế **phải chạy lại** trên khối mới, không được coi là đã xong.

---

## 3. Ô 3 và ô 4 — chưa áp dụng được, và vì sao vẫn kiểm

Hai ô này nói về **baseline mới**, mà baseline mới chưa tồn tại. Tôi vẫn kiểm trên nền cũ
để xác lập hai điều:

- **Ô 3:** hiện **chỉ có một** đường vào họ tập — `simulation.py:312` gọi
  `build_family_sequence`. Không có đường vòng nào sẵn có. Nghĩa là nếu khối mới của Trí Tâm
  xuất hiện mà **không** đi qua đó, sai lệch đó là do phần mới thêm vào, truy được ngay.
- **Ô 4:** γ chỉ có hai điểm chạm — `select_gamma.py` ghi, `make_confirmatory_configs.py`
  đọc. Không có chỗ thứ ba. Nếu khối mới đọc γ từ nơi khác thì đó là một đường mới, phải
  giải thích.

---

## 4. Điều **không** kiểm được ở vòng này

| Điều | Vì sao |
|---|---|
| Ba nhóm baseline mới có cài đúng không | Chưa có mã |
| Mỗi baseline mới có test đối chiếu liệt kê vét cạn trên cây nhỏ không (yêu cầu B2 của §3.4) | Chưa có mã |
| Khối kết quả mới có giữ n = 200 không | Chưa có khối |
| G2 có bị kích hoạt sau khi thêm baseline không | 🔴 **Đây là câu hỏi quan trọng nhất còn treo.** HNCS có lợi ở đúng **2/12** ô, ngưỡng G2 cũng đúng **2/12**. Mất một ô là phương pháp chính của cả bài chuyển sang Flat dual-risk |

---

## 5. Hai phát hiện tuần 1 — trạng thái

Cả hai đã báo ở `BaoCao/MinhHien/du_lieu/20260909_WP8_VERIFICATION_v0.1.txt`, **chưa có
quyết định của Bá Thành**, nên vẫn để mở:

| # | Phát hiện | Ảnh hưởng kết luận WP3? | Chờ gì |
|---|---|---|---|
| **F-01** | `paired_comparisons.csv` lệch 2/336 dòng ở chữ số thập phân thứ 6 của `baseline_mean`, do thứ tự cộng dấu phẩy động tại ranh làm tròn | ❌ không. `decision_table.csv` tái lập tuyệt đối; verdict/MCSE/mean_difference không đổi | Bá Thành quyết có ghi `DEVIATION_LOG` không |
| **F-02** | `--runs results/combined/all_runs.csv` sinh bảng quyết định có ô chỉ **10** seed ghép cặp, **không cảnh báo gì** | ❌ không. Bản of-record dùng đường mặc định, 336/336 ở n = 200 | Cân nhắc thêm cảnh báo khi `n_paired` không đồng nhất — đề xuất sửa mã, phải qua Bá Thành |

🔴 **F-02 sẽ thành rủi ro thật khi khối mới về.** Nếu Trí Tâm gộp kết quả mới vào
`all_runs.csv` rồi chạy `decision_report.py` trỏ vào đó, bảng quyết định sinh ra sẽ trộn
các ô 10 và 50 seed mà không ai thấy. Đề nghị **thống nhất trước**: mọi lượt sinh bảng
quyết định dùng **đường mặc định** (thư mục theo khối), không dùng `all_runs.csv`.

---

## 5b. Ba phát hiện thêm khi rà soát ranh giới công việc (09/09)

Không thuộc checklist F4, phát hiện khi tự rà xem có lấn việc ai không.

### F-03 — `MANIFEST.csv` đã lệch sẵn ở 3 tệp, trước khi tôi bắt đầu

Kiểm toàn bộ 294 mục của `governance/MANIFEST.csv`: **288 khớp, 6 lệch, 1 thiếu**. Trong đó
**3 tệp lệch mà nội dung y hệt HEAD** — tức là lệch có sẵn, không ai sửa:

| Tệp | Chủ |
|---|---|
| `BaoCao/BaThanh/du_lieu/20260905_WP1_verification_log_v1.0.txt` | Bá Thành |
| `docs/document/DART_ICD_BaoCao_ChiTiet_KetQua_Va_NoiDung_DaThucHien_31-07-2026.docx` | — |
| `pyproject.toml` | — |

Thêm: MANIFEST liệt kê `AGENTS.md` nhưng tệp đó **không tồn tại** (nó nằm trong `.gitignore`,
là sổ cá nhân — không nên được băm).

🔴 **Tôi không sửa gì cả.** `governance/` là vùng của Bá Thành. Báo để anh quyết.

### F-04 — `pip install -e .` làm lệch MANIFEST, và ai cài repo cũng gặp

Hai tệp `dart_icd_simulation_v2.egg-info/{PKG-INFO,SOURCES.txt}` được MANIFEST băm, nhưng
chúng là **build artifact** và bị `.gitignore` bỏ qua. Chạy `pip install -e .` — bước bắt
buộc trong Phụ lục của bản phân công — sinh lại chúng với nội dung khác.

Đây **là do tôi**, khi dựng môi trường. Nhưng nó sẽ xảy ra với **bất kỳ ai** cài repo lần
đầu. Cùng họ với **F-01**: MANIFEST đang băm những thứ không tái lập được ổn định, nên
không dùng làm cổng kiểm tra tự động được nếu chưa loại các mục này ra.

### F-05 — `analyze_pilot.py` chép cứng 12 ngưỡng: hai nguồn sự thật

`WP8_GO_NOGO_RULES_v1.0.md` là văn xuôi, không phải tệp máy đọc được. Nên script của tôi
phải giữ một **bản sao thứ hai** của 12 ngưỡng — đúng cái mẫu mà chính SAP §5.8 phản đối
với `M08`.

Rủi ro cụ thể: nếu Bá Thành sửa một ngưỡng qua deviation, hằng số trong script thành lạc
hậu và vẫn in ra so sánh với giá trị cũ, **không báo gì**.

🔴 **Tôi cố ý không sửa.** Cách sửa là tạo một bản ngưỡng máy đọc được — tức là **dẫn xuất
một artifact được quản trị từ tài liệu của trưởng nhóm**. Đó là quyết định của anh ấy,
không phải của người làm thống kê. Đã ghi cảnh báo ngay trên hằng `THRESHOLDS` trong mã.

---

## 6. Việc tiếp theo

1. Khi Trí Tâm nộp khối mới: chạy lại **cả 8 ô**, không chỉ ô 3 và 4. Ô 6 đặc biệt quan trọng.
2. Kiểm thêm hai ô mà §3.4 yêu cầu và checklist F4 chưa có:
   - mỗi baseline mới có test đối chiếu **liệt kê vét cạn trên cây nhỏ** (như `tests/test_crsvp.py`) không;
   - có tái hiệu chỉnh trên OOD không — nếu có thì phải báo cáo thành kịch bản riêng.
3. Chốt với Trí Tâm và Bá Thành: **không dùng `all_runs.csv`** làm đầu vào cho
   `decision_report.py`.
4. Bá Thành quyết ba việc thuộc `governance/`: F-03 (MANIFEST lệch sẵn) · F-04 (loại build
   artifact khỏi MANIFEST) · F-05 (có tạo bản ngưỡng máy đọc được không).

---

## Phụ lục — lệnh đã chạy

```bash
.venv/Scripts/python.exe -m unittest discover -s tests -v     # 95 test pass
```

Các ô kiểm được chạy trực tiếp trên `results/confirmatory/`, **chỉ đọc**, không ghi. Hash
of-record đã kiểm lại sau khi rà: không đổi.
