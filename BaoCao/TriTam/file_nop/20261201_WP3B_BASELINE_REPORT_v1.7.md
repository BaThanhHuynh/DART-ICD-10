# WP3B v1.7 — Kiểm nguồn gốc hai khối baseline

Ngày kiểm: **01/12/2026** · Việc 4 tuần 09 · Hạn theo phiếu: 30/11/2026, hoàn thiện kiểm muộn 1 ngày; chưa tính là đã nộp. AI thực hiện đối chiếu và soạn; Trí Tâm kiểm trước khi gửi Minh Hiền, Hiền chuyển Bá Thành rà kết luận (d).

Đã đối chiếu metadata, mã nguồn và config hai khối · Kiểm bằng lệnh 37 dòng, đối chiếu blob Git và đọc diff · **(d) PASS theo cách kiểm nguồn gốc của QĐ23**; chưa có xác nhận nghiệm thu độc lập.

## 1. Đã làm

Bản này cập nhật riêng kết luận (d) còn mở ở [v1.6](20261109_WP3B_BASELINE_REPORT_v1.6.md), theo [hướng dẫn v1.4, việc 4](../../BaThanh/file_nop/20261127_NHAN_XET_TRI_TAM_v1.4.md) và [D01 v1.2, QĐ23](../../BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md). Hai khối: `results/wp3b_confirmatory_20260911/` (19 phương pháp, 12 ô) và `results/wp3b_dev018_supplementary_20260929/` (2 phương pháp, 12 ô). Bảng 102 dòng và diễn giải hiệu năng được giữ ở v1.6; không tính lại hoặc thay đổi số liệu.

**Kết luận (d): PASS.** 24/24 ô khớp mã nguồn với commit ghi trong metadata và khớp config hiện có với mã băm đã ghi; 12 cặp ô giống config sinh dữ liệu, repetitions, seed_offset, n_test và n_calibration_values. Hai tệp mã khác chỉ sửa luồng U APS/RAPS, truyền dataset_seed và bổ sung metadata, không sửa sinh ca tổng hợp. Đây là PASS của phép kiểm nguồn gốc đã duyệt; không phải phép so byte của các ca đã sinh hoặc một lần tái lập độc lập. Hạn chế hash seed còn nguyên ở mục 3.

Dữ liệu kiểm gọn: [CHECK v1.0](../du_lieu/20261201_WP3B_V1_7_CHECK_v1.0.json). Không chạy lại mô phỏng, không ghi vào hai thư mục kết quả, không đổi gamma hoặc snapshot v1.6.

## 2. Cách kiểm chứng

### 2.1. Lệnh nguyên văn và 37 dòng đầu ra

Chạy từ gốc repo, Git Bash, ngày 01/12/2026 trên HEAD `60a9952`. Lệnh thoát 0, stderr rỗng. Quy tắc `keep` bỏ `methods` và khóa bắt đầu `_` đúng hướng dẫn; không diễn giải thành toàn bộ config giống từng byte.

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe - <<'EOF'
import glob, hashlib, json, subprocess
A, B = "results/wp3b_confirmatory_20260911", "results/wp3b_dev018_supplementary_20260929"
def blob(commit, path):
    return subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True).stdout
def sha(b):
    return hashlib.sha256(b).hexdigest()
def norm(p):
    return p.replace(chr(92), "/").split("DART-ICD-10/")[-1]
meta = {}
for block in (A, B):
    for f in sorted(glob.glob(block + "/*/run_metadata.json")):
        d = json.load(open(f, encoding="utf-8"))
        cell = norm(f).split("/")[-2]
        src_ok = all(sha(blob(d["git_commit"], p)) == h for p, h in d["source_sha256"].items())
        raw = open(norm(d["config"]), "rb").read()
        cfg_ok = d["config_sha256"] in (sha(raw), sha(raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")))
        meta[(block, cell)] = d
        print(block.split("/")[1], cell, d["git_commit"][:8], "dirty=" + str(d["git_dirty"]),
              "hashseed=" + str(d.get("PYTHONHASHSEED", "khong_ghi")),
              "src=" + ("KHOP" if src_ok else "LECH"), "cfg=" + ("KHOP" if cfg_ok else "LECH"))
print("--- so hai khoi, cung o")
for (block, cell), a in meta.items():
    if block != A:
        continue
    b = meta[(B, cell)]
    keep = lambda c: {k: v for k, v in c.items() if k != "methods" and not k.startswith("_")}
    same_cfg = keep(a["config_snapshot"]) == keep(b["config_snapshot"])
    diff = sorted(p for p in a["source_sha256"] if a["source_sha256"][p] != b["source_sha256"].get(p))
    same_n = all(a[k] == b[k] for k in ("repetitions", "seed_offset", "n_test", "n_calibration_values"))
    print(cell, "cfg_sinh_du_lieu=" + ("GIONG" if same_cfg else "KHAC"),
          "rep_seed_n=" + ("GIONG" if same_n else "KHAC"), "tep_ma_khac=" + ",".join(diff))
EOF
```

```text
wp3b_confirmatory_20260911 unbalanced_30__high_ambiguity 1bd20260 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_30__id_moderate 1bd20260 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_30__long_tail d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_30__ood_cross_chapter d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_30__overconfident_shift d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_30__q_mismatch d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_40__high_ambiguity d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_40__id_moderate d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_40__long_tail d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_40__ood_cross_chapter d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_40__overconfident_shift d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_confirmatory_20260911 unbalanced_40__q_mismatch d2220130 dirty=True hashseed=khong_ghi src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_30__high_ambiguity e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_30__id_moderate e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_30__long_tail e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_30__ood_cross_chapter e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_30__overconfident_shift e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_30__q_mismatch e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_40__high_ambiguity e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_40__id_moderate e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_40__long_tail e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_40__ood_cross_chapter e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_40__overconfident_shift e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
wp3b_dev018_supplementary_20260929 unbalanced_40__q_mismatch e08bdbe0 dirty=True hashseed=0 src=KHOP cfg=KHOP
--- so hai khoi, cung o
unbalanced_30__high_ambiguity cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_30__id_moderate cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_30__long_tail cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_30__ood_cross_chapter cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_30__overconfident_shift cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_30__q_mismatch cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_40__high_ambiguity cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_40__id_moderate cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_40__long_tail cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_40__ood_cross_chapter cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_40__overconfident_shift cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
unbalanced_40__q_mismatch cfg_sinh_du_lieu=GIONG rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py
```

Kiểm thêm từng `git show` có mã thoát 0: đủ **264/264** blob mã nguồn khớp SHA-256 (11 tệp × 24 ô). Với config, lệnh trên so byte tệp hiện có và biến thể xuống dòng CRLF với `config_sha256`, không tự đối chiếu blob config ở commit mã. Ví dụ config bổ sung `results/wp3b_dev018_supplementary_20260929/configs/unbalanced_30__high_ambiguity.json` chưa tồn tại tại `e08bdbe0` (Git trả 128); không gọi config đó là blob khớp ở chính commit mã. Dấu vết config thực dùng là `config_sha256` và `config_snapshot` trong metadata.

### 2.2. Hai commit của khối xác nhận

Hai ô `unbalanced_30__high_ambiguity` và `unbalanced_30__id_moderate` ghi `1bd20260`; mười ô còn lại ghi `d2220130`. Không quy cả khối về một commit. Kiểm hai tệp liên quan giữa hai commit:

```bash
git diff --stat 1bd2026 d222013 -- dart_icd_v2/simulation.py experiments/run_v2.py
```

Đầu ra **rỗng**, mã thoát 0. Do đó việc đọc diff `d2220130` → `e08bdbe0` dưới đây cũng bao quát hai ô chạy trên `1bd20260` đối với hai tệp này.

### 2.3. Phần mã thay đổi và hàm thực sự chứa thay đổi

Đã đọc cả hai diff đầy đủ, rồi dùng `-U0` để lấy vị trí và mở source ở từng commit để xác định hàm; không dùng tên ở tiêu đề hunk thay cho hàm chứa dòng sửa:

```bash
git diff d2220130 e08bdbe0 -- dart_icd_v2/simulation.py
git diff d2220130 e08bdbe0 -- experiments/run_v2.py
git diff -U0 d2220130 e08bdbe0 -- dart_icd_v2/simulation.py
git diff -U0 d2220130 e08bdbe0 -- experiments/run_v2.py
```

`simulation.py`: `build_case_sequences` (bản mới dòng 304–332) thêm dataset_seed (309–310), sửa mô tả (315–316) và dùng RNG `[method.seed, dataset_seed, stream]` ở dòng 320. `run_method_on_cases` (335–368) bắt buộc/truyền dataset_seed ở 342, 345, 351; `calibrate_case_sequences` (371–406) bỏ mặc định seed=0 ở 372. Đây là luồng dựng tập/ngẫu nhiên hóa U và truyền seed của DEV-018. `generate_cases` (238–266) cùng các hàm sinh đầu vào trước đó không đổi: so trực tiếp source, dòng 1–303 giống nhau.

```diff
diff --git a/dart_icd_v2/simulation.py b/dart_icd_v2/simulation.py
index 3c8d526..4720170 100644
--- a/dart_icd_v2/simulation.py
+++ b/dart_icd_v2/simulation.py
@@ -308,0 +309,2 @@ def build_case_sequences(
+    *,
+    dataset_seed: int,
@@ -313 +315,2 @@ def build_case_sequences(
-    seed, so a run is reproducible and the two splits never share draws.
+    and dataset seeds, so dataset repetitions resample U while APS/RAPS
+    with the same method seed retain common draws within each split.
@@ -317 +320 @@ def build_case_sequences(
-        rng = np.random.default_rng([method.seed, stream])
+        rng = np.random.default_rng([method.seed, dataset_seed, stream])
@@ -339 +342 @@ def run_method_on_cases(
-    dataset_seed: int = 0,
+    dataset_seed: int,
@@ -342 +345 @@ def run_method_on_cases(
-        spec, calibration_cases, method, "calibration"
+        spec, calibration_cases, method, "calibration", dataset_seed=dataset_seed
@@ -348 +351 @@ def run_method_on_cases(
-    test_sequences = build_case_sequences(spec, test_cases, method, "test")
+    test_sequences = build_case_sequences(spec, test_cases, method, "test", dataset_seed=dataset_seed)
@@ -369 +372 @@ def calibrate_case_sequences(
-    spec, sequences, cases, method, alpha, delta, dataset_seed=0, dual_calibration=None,
+    spec, sequences, cases, method, alpha, delta, dataset_seed, dual_calibration=None,
```

`run_v2.py`: `_task_worker` (91–164) truyền task seed khi dựng family ở dòng 114 và 116; RNG sinh dữ liệu và hai lệnh `generate_cases` ở dòng 98–100 không đổi (đoạn 91–102 giống nhau). `main` (228–361) chỉ thêm trường `PYTHONHASHSEED` và `u_scheme` ở 343–344. Không đổi hàm tạo dữ liệu hay cách gọi sinh ca.

```diff
diff --git a/experiments/run_v2.py b/experiments/run_v2.py
index 72a80df..8ca5998 100644
--- a/experiments/run_v2.py
+++ b/experiments/run_v2.py
@@ -114 +114 @@ def _task_worker(task: dict[str, Any]) -> list[dict[str, Any]]:
-                spec, calibration_cases, method, "calibration"
+                spec, calibration_cases, method, "calibration", dataset_seed=task["seed"]
@@ -116 +116 @@ def _task_worker(task: dict[str, Any]) -> list[dict[str, Any]]:
-            test_sequences = build_case_sequences(spec, test_cases, method, "test")
+            test_sequences = build_case_sequences(spec, test_cases, method, "test", dataset_seed=task["seed"])
@@ -342,0 +343,2 @@ def main() -> None:
+        "PYTHONHASHSEED": os.environ.get("PYTHONHASHSEED"),
+        "u_scheme": "method_dataset_split_v1",
```

`git status --short -- BaoCao/TriTam/file_nop/20261109_WP3B_BASELINE_REPORT_v1.6.md BaoCao/TriTam/du_lieu/20261109_WP3B_V1_6_CHECK_v1.0.json` trả đầu ra rỗng. Phạm vi việc 4 chỉ có hai tệp mới của v1.7; các sản phẩm tuần 09 khác được chuẩn bị riêng trong cùng phiên.

## 3. Chưa làm được

Khối xác nhận không ghi `PYTHONHASHSEED` (`hashseed=khong_ghi`), trong khi khối bổ sung ghi `0`; vì vậy chưa xác minh hai lần chạy dùng cùng hash seed hoặc các ca đầu vào giống từng byte. Theo [tri_thuc_bay §7.12](../../../docs/knowledge/tri_thuc_bay.md), hash seed có thể ảnh hưởng kết quả của họ tất định; Bá Thành đang xử ở WP1. Không tự sửa vấn đề này hoặc suy PASS nguồn gốc thành giải quyết hạn chế hash seed. Chưa có lần rà độc lập kết luận (d) của v1.7 hoặc biên nhận gửi mới.

## 4. Giả định đã dùng

Dùng `source_sha256`, `config_sha256` và `config_snapshot` đã ghi trong metadata làm bằng chứng đầu vào mã/config tại thời điểm chạy, theo QĐ23. Hash mã nguồn là byte chính xác của blob Git; hash config cho phép khác xuống dòng đúng lệnh được giao. Config sinh dữ liệu được so sau khi bỏ trường phương pháp và khóa chú thích `_`; không giả định các phương pháp của hai khối giống nhau.

## 5. Kết quả âm / điều không như mong đợi

Cả 24 ô đều `git_dirty=true`; phép kiểm cho thấy 264 dấu vân tay mã vẫn khớp Git, không có nghĩa toàn working tree lúc chạy sạch. Khối xác nhận thiếu hash seed; kiểm này không phục hồi thông tin bị thiếu. Config bổ sung nêu ở mục 2.1 không có tại commit mã. Không có dữ liệu fingerprint từng ca để làm kiểm byte trực tiếp. Các kết quả âm về IC/MM/OOD và giới hạn comparator trong v1.6 vẫn còn hiệu lực; không suy luận hiệu năng mới từ PASS nguồn gốc.

## 6. Đề xuất việc tiếp theo

Trí Tâm kiểm rồi commit/push hai tệp mới và nhắn Minh Hiền: «WP3B v1.7: (d) PASS theo QĐ23; 24/24 ô khớp mã/config, 12/12 cặp cùng cấu hình sinh dữ liệu; còn hạn chế PYTHONHASHSEED của khối xác nhận.» Minh Hiền chuyển Bá Thành rà kết luận (d). Không chạy lại hai khối hoặc thay kết quả khóa trong phạm vi việc này.
