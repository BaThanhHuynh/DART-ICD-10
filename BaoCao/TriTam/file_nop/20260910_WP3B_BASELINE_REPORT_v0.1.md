# Báo cáo Trí Tâm — 2026-09-10

WP3 bổ sung / DEV-006 / F-02. Trạng thái: **mã để rà soát, kiểm thử và smoke đã hoàn tất; chưa xác nhận khoa học bổ sung**. Trợ lý hỗ trợ triển khai theo ủy quyền của Trí Tâm; người dùng sẽ kiểm tra và tự commit. HEAD trước sửa: `68593688e88bc62eec2cd00fc8c136a25fecd4a6`.

## 1. Đã làm

| Việc | Sản phẩm | Phạm vi đã hoàn tất |
|---|---|---|
| DEV-006 | `experiments/run_v2.py`; `tests/test_run_provenance.py` | Metadata cho lượt chạy mới: HEAD, dirty state, UTC bắt đầu/kết thúc, elapsed seconds, hash nguồn/config, snapshot cấu hình và method specs. |
| Set-valued target | `dart_icd_v2/families.py`; `dart_icd_v2/target_baselines.py` | Họ LAC qua constructor chung; min-score set-target CP và pessimistic partial-max CP trên chỉ số grid. |
| Ambiguous ground truth | `dart_icd_v2/target_baselines.py` | MC CP m=1/m=10; correction giữ phụ thuộc theo ca; m>1 dùng eta=delta/2. |
| Risk ablation | `tests/test_runner_integration.py` | Rà chức năng đã có; thêm test chọn đúng ngưỡng intersection/mass/dual. Không viết lại baseline trùng. |
| Ghép cặp | `dart_icd_v2/simulation.py`; runner; integration tests | Dữ liệu sinh đúng một lần mỗi split; thêm/bớt/đổi thứ tự phương pháp không đổi dữ liệu hoặc kết quả các phương pháp còn lại. |
| F-02 | `experiments/decision_report.py`; `tests/test_decision_input.py` | Từ chối all_runs/partial, trùng dòng, trộn settings, thiếu seed/role. Mặc định kiểm đủ seed 0–199 trước khi viết kết luận. |
| Lưới để rà | `experiments/prepare_wp3b.py`; `configs/wp3b/*.json` | 12 ô, giữ 14 phương pháp cũ và thêm 5 cấu hình; gamma đối chiếu file khóa. Config vẫn là 200 seed, n_cal=150, n_test=300. |
| Dữ liệu kiểm chứng | `results/wp3b_smoke_20260910/` | Đủ 12 ô × 2 seed × 19 phương pháp = 456 dòng raw; n_cal=n_test=30; seed 800000–800001. |
| So sánh bổ sung | `experiments/compare_baselines.py`; `results/wp3b_smoke_20260910/analysis/` | 1.512 ước lượng ghép cặp với MCSE, đánh dấu exploratory; không ra quyết định giữ/bỏ HNCS. |
| Nhật ký và trạng thái | `AGENTS.md`; `governance/DEVIATION_LOG.csv`; `governance/ARTIFACT_STATUS.csv` | DEV-006 ghi sửa cho dữ liệu mới; DEV-008 ghi phạm vi adaptation; DEV-009 ghi F-02. Tất cả phê duyệt vẫn pending. |

Đặc tả, công thức, nguồn gốc và giới hạn: [20260910_WP3B_BASELINE_SPEC_v0.1.md](20260910_WP3B_BASELINE_SPEC_v0.1.md). Không gọi các mode CP là dual CRC: `lac_dual` là đối chứng cùng CRC; các mode CP có calibrator và target được ghi riêng trong raw rows. Hai phiếu sàng lọc WP2 không bị sửa.

## 2. Cách kiểm chứng

Từ gốc repo, dùng `.venv/Scripts/python.exe`, `PYTHONIOENCODING=utf-8`. Lệnh kiểm thử:

```powershell
& .venv/Scripts/python.exe -m unittest discover -s tests -v
```

Output cuối thực tế, lưu trong `BaoCao/TriTam/du_lieu/20260910_WP3B_TESTS_after_v0.1.txt`:

```text
Ran 125 tests in 16.019s

OK
```

Trước sửa: 95 tests pass (`...TESTS_before_v0.1.txt`). Test mới được tạo trước hàm tương ứng và có log fail do hàm/module chưa tồn tại (`...TESTS_red_v0.1.txt`). Các đối chiếu quan trọng: vét cạn mọi tập supported không rỗng trên cây ba lá; đối chiếu giao/bao chứa trực tiếp; vét cạn score có ties theo công thức p-value MC; bắt được trường hợp correction nm độc lập cho ngưỡng khác; thay target test không đổi ngưỡng hoặc kích thước tập; thứ tự phương pháp không đổi kết quả; CLI metadata với override khác snapshot.

Smoke chạy qua CLI thực, `MPLBACKEND=Agg`, `PYTHONHASHSEED=0`, workers=2. Lệnh đủ và cách chạy vào thư mục mới nằm trong `results/wp3b_smoke_20260910/README.md`; log đầy đủ là `...20260910_WP3B_SMOKE_v0.1.txt`.

```powershell
& .venv/Scripts/python.exe experiments/decision_report.py --output-dir results/scratch/wp3b_decision_check
& .venv/Scripts/python.exe experiments/compare_baselines.py --runs results/wp3b_smoke_20260910 --output-dir results/wp3b_smoke_20260910/analysis --expected-repetitions 2 --seed-offset 800000
& .venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260910_WP3B_verify_v0.1.py
```

Trích output kiểm chứng thực tế (`...VERIFICATION_v0.1.txt`):

```text
PASS: 12 cells x 2 paired seeds x 19 methods; full streams, no duplicates
PASS: every HNCS gamma matches LOCKED_PARAMETERS; validation not rerun
PASS: all 12 metadata files have real commit/dirty state, UTC timing, effective args and matching source/config hashes
PASS: all fields of the 12 of-record decision rows reproduce exactly in scratch
PASS: all 336 original comparisons retain n_paired=200
INFO: original comparison rounding differences (existing F-01): []
PASS: all legacy columns of 14 existing methods match HEAD 68593688e88bc62eec2cd00fc8c136a25fecd4a6 exactly on the same dataset
```

Kiểm hồi quy lấy mã HEAD bằng Git vào thư mục tạm và chạy độc lập, cùng dataset của một ô smoke. Đây là kiểm khớp 14 phương pháp trên một dataset, không phải chạy lại toàn bộ mô phỏng xác nhận cũ. Bảng quyết định và 336 so sánh cũ được tái lập từ raw xác nhận hiện có; không ghi đè kết quả gốc.

## 3. Chưa làm được

- Chưa chạy lưới xác nhận bổ sung 200 seed. Config đã chuẩn bị để rà; smoke không được dùng cho quyết định chính hoặc thay kết luận WP3/WP8.
- Chưa cài credal-region/IHDS (nhánh tùy khả thi). Nhóm ambiguous đã có MC CP, nhưng không có vùng simplex hoặc phép chuyển IHDS được kiểm chứng.
- Đây là baseline thích nghi trên grid của DART. Chưa tái hiện pipeline huấn luyện PRODEN/CP-PLL, score liên tục nguyên bản hoặc MC Algorithm 2.
- Chưa hoàn tất WP2: không tự điền quyết định dưới danh tính Trí Tâm/Bá Thành và không tự chốt ma trận v1.0.
- Manifest vẫn stale. Ngay trước sửa mã, công cụ đã báo `32 added, 0 removed, 7 changed`; có thay đổi từ tài liệu/thiết lập phiên trước và phần việc của thành viên khác. Log kiểm tra cuối: `...20260910_WP3B_MANIFEST_CHECK_v0.1.txt`. Không tái sinh manifest hoặc khai đã qua cổng WP1.
- Chưa commit/push; không thay đổi staging của người dùng. DEV-006 có bằng chứng sửa kỹ thuật nhưng việc đóng/duyệt chính thức để nhóm rà.

## 4. Giả định đã dùng

- `A_sup` ánh xạ sang tập ứng viên cho partial-max; target kiểm định trong DART là supported containment, không nhãn đúng duy nhất của bài gốc.
- MC lấy mẫu từ q_sup trên calibration, ghép đích với missed expert mass delta. q_sup là phân phối tổng hợp ý kiến, không xác suất chẩn đoán thật.
- Grid 101, m=1 và m=10 được ấn định trong đặc tả trước smoke; không chọn theo kết quả test. Primary alpha/delta/gamma và dữ liệu không đổi.
- Giữ calibrator riêng cho CP là thay đổi phạm vi so sánh được nêu trong DEV-008, cần rà trước xác nhận. Bản này chỉ kiểm tính đúng của triển khai và tích hợp.

## 5. Kết quả âm / điều không như mong đợi

- Lượt smoke đầu ở ô đầu tiên lỗi Tk vì thiếu `init.tcl` tại bước vẽ hình, trước khi có metadata hoàn tất. Đã chạy lại bằng Agg; giữ nguyên trace lỗi trong log. Có cảnh báo không ghi được font cache mặc định, nhưng lần chạy lại hoàn tất; README chỉ cách đặt MPLCONFIGDIR ở nơi ghi được.
- Lần kiểm đầu so byte CSV bị fail vì repo dùng LF, writer tạo CRLF trên Windows. So toàn bộ hàng/cột xác nhận nội dung khớp; log lỗi giữ trong `...VERIFICATION_first_attempt_v0.1.txt`. Không gọi khác định dạng là thay đổi kết luận.
- Set-min và intersection CRC trên cùng chỉ số có thể cho đúng cùng ngưỡng khi correction khả thi. Điều này có test xác nhận; không xem hai tên baseline là hai cải tiến độc lập.
- MC nhiều nhãn dùng cận bảo thủ hơn qua eta=delta/2. Không mặc định m lớn hiệu quả hơn m=1; smoke quá nhỏ để kết luận lợi/hại.
- Manifest chưa đạt; dữ liệu vẫn hoàn toàn tổng hợp; không có kết quả mới cho phép tuyên bố lâm sàng, tính mới hoặc bảo đảm OOD.

## 6. Đề xuất việc tiếp theo

1. Trí Tâm rà diff, đặc tả và log rồi tự commit. `AGENTS.md` vẫn được ignore và không lên Git.
2. Bá Thành/Minh Hiền rà DEV-008: chấp nhận định nghĩa grid score, mapping target và MC risk level trước khi cho lưới bổ sung trở thành xác nhận. Mã/config đã đủ cụ thể để rà.
3. Sau khi chốt, chạy mỗi config WP3B vào khối kết quả mới với 200 seed; lưu raw, metadata và paired MCSE. Giữ gamma khóa; không chạy lại chọn gamma; không dùng all_runs.csv. Báo cáo mọi scenario, gồm kết quả bất lợi và OOD chỉ ở mức thực nghiệm.
4. Tiếp tục hai lượt đọc WP2 độc lập và buổi ghép quyết định. Phần chuẩn bị thuật toán trong phiên này không thay thế bước đó.
