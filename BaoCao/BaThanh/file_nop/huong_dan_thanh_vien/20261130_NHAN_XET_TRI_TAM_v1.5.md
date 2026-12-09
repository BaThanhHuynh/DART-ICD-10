# Hướng dẫn việc tiếp theo — Trí Tâm · v1.5

- **Ngày:** 2026-11-30 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.3
  (`BaoCao/BaThanh/file_nop/20261130_DECISION_AND_DEVIATION_v1.3.md`) QĐ27, QĐ28; D01 v1.2 QĐ19, QĐ21.
- **Thay v1.4 (27/11).** Hướng dẫn v1.4 đã lên git trước 28/11 (Minh Hiền làm theo bản cùng commit được), nhưng tới
  30/11 anh chưa thấy commit nào của em sau 26/11. **Việc 1 và 3 đã trễ hai ngày** (hạn 28/11); việc 4 và 5 hạn hôm
  nay. Anh ghi trễ vào báo cáo tuần. Hạn mới (chờ anh ký D01 v1.3): việc 1, 3 → **02/12**; việc 4, 5 → **03/12**;
  B1 → **08/12**. Nội dung việc **không đổi**, trừ một câu thêm ở việc 4 bước 5 (anh đã khoanh được dòng mã làm γ
  phụ thuộc hash seed). Vướng chỗ nào thì nhắn Minh Hiền **ngay trong ngày**, đừng để tới hạn.
- **Thay v1.3 (26/11).** Bản v1.3 anh chưa đẩy lên git nên em chưa có; v1.4 giữ nguyên nội dung v1.3, chỉ dời hạn
  việc 1 từ 27/11 sang **28/11**. Các hạn khác không đổi. Em gửi bài cho Minh Hiền; Hiền rà theo việc 7 trong
  hướng dẫn của Hiền (`BaoCao/BaThanh/file_nop/20261127_NHAN_XET_MINH_HIEN_v1.4.md`).
- **Thay v1.2.** Anh đã nhận bài em nộp 25–26/11: abstract `legacy_seed`, mục CHANGELOG, PRISMA v1.0 và v1.1, báo
  cáo tuần 08 v1.1, nhật ký gửi v1.1. Nhận xét từng bài nằm ở mục «Nhận xét bài đã nộp». Bản này cũng trả lời
  Q1–Q7.
- **Đầu mối.** Đúng như em ghi: Minh Hiền điều phối phần của em từ 19/09 (DEV-020). Em gửi bài, hỏi việc hằng ngày
  với Minh Hiền. Bốn thứ vẫn do anh quyết: sửa registry, ghi dòng DEV, đổi hạn, đổi phạm vi việc.

## Tóm tắt 30 giây

- **Gấp nhất (02/12, đã trễ):** guideline v2.3 sửa năm điểm. B1 của cả nhóm chờ việc này.
- **Abstract 9 `legacy_seed`:** PASS, xong.
- **CHANGELOG (02/12, đã trễ):** sửa một dòng sai. Mã DEV-055 đã vào ở `c1cc327`, không phải «No change».
- **Baseline v1.7 (03/12):** **không chạy lại 29 giờ nữa.** Chạy một lệnh kiểm nguồn gốc, mất khoảng một phút, rồi
  viết báo cáo.
- **PRISMA v1.2 (03/12):** thêm bảng số thô trước registry và một câu kết luận cho mỗi nhóm trùng.
- **B1 (08/12):** em là người đọc A, sau khi Minh Hiền ghi PASS cho v2.3.
- **Không sửa registry v2.2 đã khoá.** Mọi bổ sung ra tệp riêng.

| # | Việc | Trạng thái 30/11 | Hạn mới | Đạt khi |
|---|---|---|---|---|
| 1 | Guideline v2.3 sửa năm điểm | **trễ** (hạn cũ 28/11) | **02/12** | Năm điểm đóng; có dòng «Thay v2.2» |
| 2 | Abstract cho 9 `legacy_seed` | **PASS** | — | Xong |
| 3 | Sửa mục CHANGELOG 2026-11-16 | **trễ** (hạn cũ 28/11) | **02/12** | Có dòng mã DEV-055 và mục Governance |
| 4 | Baseline v1.7: kiểm nguồn gốc | chưa nộp | 03/12 | (d) ghi PASS hoặc FAIL, kèm đầu ra lệnh |
| 5 | PRISMA v1.2 (D04) | v1.1 PASS phần registry | 03/12 | Có bảng số thô; 12 nhóm có kết luận |
| 6 | Đọc B1, người đọc A | chờ việc 1 | 08/12 | `khoa` in «DA KHOA» trước buổi so |

## Nhận xét bài đã nộp

| Bài | Kết quả | Anh kiểm bằng cách nào |
|---|---|---|
| `20261125_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv` | **PASS** | Đủ 9 mã đúng danh sách, tiêu đề khớp registry, mỗi dòng có nguồn và ngày lấy. SHA-256 registry vẫn `6916916c`. |
| Mục CHANGELOG 2026-11-16 (`720ea4f`) | **FAIL một dòng** | Em ghi «Code and tests — No change». Sai: DEV-055 (16/11) đổi `analyze_pilot.py`, `WP8_THRESHOLDS.json` và test, vào ở `c1cc327`. Lỗi gốc ở khung v1.2 của anh; khung v1.3 đã sửa nhưng em làm theo v1.2. |
| PRISMA v1.1 | **PASS phần registry** | Anh chạy lại lệnh nhúng, đầu ra khớp khối JSON từng số. Hai luồng tách đúng: 730 → 717 → 705 → 698 và 9 → 9, tổng 707. Còn thiếu hai thứ, xem việc 5. |
| Báo cáo tuần 08 v1.1 | PASS hình thức | Ghi trễ hạn thật (việc 1 và 3 trễ 5 ngày). Kết quả âm có ghi. Tốt. |
| Nhật ký gửi v1.1 | PENDING | Chưa có ngày gửi thực tế. Gửi Minh Hiền xong thì em ghi ngày, kênh, biên nhận vào v1.2. |

## Trả lời Q1–Q7

| Câu | Trả lời |
|---|---|
| Q1 · Fingerprint | Không cần tự tính. `run_v2.py` đã ghi `source_sha256` (11 tệp mã) và `config_sha256` vào từng `run_metadata.json`. Việc 4 so các mã này với git. |
| Q2 · Phạm vi phương pháp, commit | Hai khối như v1.6: `results/wp3b_confirmatory_20260911/` (19 phương pháp, commit `1bd2026` ở 2 ô, `d222013` ở 10 ô) và `results/wp3b_dev018_supplementary_20260929/` (2 phương pháp, commit `e08bdbe`). Không chạy lại, xem việc 4. |
| Q3 · Môi trường | `.venv/Scripts/python.exe`, `PYTHONIOENCODING=utf-8`. Chạy test thì thêm `PYTHONHASHSEED=0`. |
| Q4 · Thư mục kết quả | Không tạo thư mục kết quả mới. Không sửa hai thư mục cũ. Chỉ nộp hai tệp ở việc 4. |
| Q5 · Hạn mới | 30/11 (v1.4). Nay dời theo bảng trên: 02/12 và 03/12. |
| Q6 · Ba nhãn, mã U | **include** ghi `supporting_text`. **exclude** ghi đúng một mã E (E01 hoặc E02). **uncertain** ghi đúng một mã U (U01–U04) và `unresolved_question`; ghi U02 thì `fulltext_needed = true`. |
| Q7 · Ai chọn 20 bài mới | Anh chọn, bằng script `BaoCao/BaThanh/du_lieu/20261125_WP2_tao_B1_registry_v0.1.py`, seed 20261125, rút từ 668 bài chưa ai đọc. Kết quả: `BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv`. |
| ACM | Anh trả lời riêng qua Zalo. Tới lúc đó PRISMA giữ dòng ACM như v1.1. |

## Trước khi bắt đầu (5 phút)

1. Kéo bản mới nhất về: `git pull`.
2. Kiểm ba thứ:

```bash
grep -n "FAIL" BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md
```

```bash
ls BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv
```

```bash
sha256sum BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv
```

3. Lệnh 1 phải ra dòng 51 (lời rà của Minh Hiền). Lệnh 2 phải có tệp. Lệnh 3 phải bắt đầu `6916916c`. Sai một
   trong ba thì **dừng, nhắn Minh Hiền**.

## Việc 1 — Guideline v2.3 sửa năm điểm · hạn 02/12 (đã trễ)

**Để làm gì:** Minh Hiền rà v2.2 ra FAIL (dòng 51). Hai người đọc không thể đọc B1 trên một hướng dẫn còn chỗ hở:
mỗi người hiểu một kiểu thì kappa đo sai.

**Làm thế nào:**

1. Chép v2.2 thành `BaoCao/TriTam/file_nop/20261127_WP2_SCREENING_GUIDELINE_v2.3.md` (đổi ngày theo ngày em làm).
   Không sửa tệp v2.2.
2. Dòng 1: đổi «v2.2 • 16/11/2026» thành «v2.3 • <ngày>». Dòng 3: viết lại thành «Bản này thay
   20261116_WP2_SCREENING_GUIDELINE_v2.2.md …».
3. Sửa đúng năm điểm (QĐ19), không đổi gì khác:
   - **Dòng 15 (uncertain):** «điền mã U» → «ghi **đúng một** mã U, không nối văn xuôi vào ô mã», như câu exclude.
   - **Dòng 33 (`MA_LY_DO`):** **giữ nguyên** câu ngừng dùng `MA_LY_DO v0.1`. Không thêm chỗ nào khác nhắc tên này.
     Minh Hiền sẽ kiểm bằng `grep -n "MA_LY_DO"`: phải ra đúng một dòng.
   - **Dòng 41 (survey):** thêm câu: survey liên quan mà **chưa truy được bài gốc B** thì ghi **uncertain + U02**,
     `unresolved_question` «chưa truy được bài gốc B».
   - **Dòng 29 hoặc 45:** thêm câu: «Ghi U02 thì `fulltext_needed = true`.»
   - **Dòng 47:** ghi đủ lệnh `kiem` và `khoa` có đường dẫn. Chép ba lệnh `tao`, `kiem`, `khoa` từ việc 6 dưới đây
     (thay `PHIEU_DOC_A` bằng `<tệp phiếu>`).
4. Dòng nộp (cuối tệp): xoá lời rà v2.2, ghi «v2.3 đóng năm điểm FAIL ngày 25/11 (DEV-058) · Minh Hiền rà hình
   thức: (chờ)».

**Nghiệm thu — đạt khi:**

- ☐ Năm điểm trên đều có; ngoài năm điểm và dòng 1, 3, dòng nộp, không dòng nào khác.

```bash
git diff --no-index --stat BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md BaoCao/TriTam/file_nop/20261127_WP2_SCREENING_GUIDELINE_v2.3.md
```

- ☐ `grep -n "MA_LY_DO"` trên v2.3 ra đúng một dòng.

**Nộp:** commit `docs(wp2): screening guideline v2.3 closes form-review findings`, nhắn Minh Hiền và anh. Không tự
ghi dòng DEV-058: anh ghi.

## Việc 2 — Abstract cho 9 bản ghi `legacy_seed` · PASS

Xong. Không làm gì thêm. Tệp `BaoCao/TriTam/du_lieu/20261125_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv` giữ nguyên.

## Việc 3 — Sửa mục CHANGELOG 2026-11-16 · hạn 02/12 (đã trễ)

**Để làm gì:** CHANGELOG tách mã, dữ liệu, protocol, kết quả để không ai nhầm đổi kết quả với đổi mã. Dòng «No
change» nói ngày 16/11 không đổi mã. Người đọc sẽ tin sai rằng `analyze_pilot.py` không đổi.

**Làm thế nào:**

1. Mở `CHANGELOG.md`, mục `## Unreleased — 2026-11-16` (dòng 6).
2. Trong `### Code and tests`, thay dòng `- No change (DEV-052, DEV-053, DEV-054).` bằng:

```text
- analyze_pilot reads G1b on the 95% case-bootstrap interval and prints Wilson for comparison (DEV-055; c1cc327, 2026-11-18).
```

3. Thêm mục này ngay dưới `### Code and tests`, trước `### Data`:

```text
### Governance

- WP8_THRESHOLDS.json reading rule for G1b changed to bootstrap_theo_ca_95; no threshold value changed (DEV-055).
```

4. Không đổi dòng nào khác trong mục 16/11. Không đụng mục 2026-10-21 trở xuống.

**Nghiệm thu — đạt khi:**

- ☐ Lệnh này ra đúng hai dòng, một dòng mỗi ý trên:

```bash
grep -n "DEV-055" CHANGELOG.md
```

- ☐ `grep -c "No change (DEV-052" CHANGELOG.md` ra `0`.
- ☐ Diff chỉ chạm mục 16/11: `git diff --stat CHANGELOG.md` ra một tệp, không quá 5 dòng thêm, 1 dòng xoá.

**Nộp:** commit `docs: changelog records DEV-055 code change on 2026-11-16`, nhắn Minh Hiền.

## Việc 4 — Baseline v1.7: kiểm nguồn gốc · hạn 03/12

**Để làm gì:** kiểm tra (d) «hai khối dùng cùng input» còn PENDING vì cả hai metadata ghi `git_dirty=true`. Kế
hoạch v1.2 là chạy lại cả hai khối trên cây sạch. Anh đo lại: khối xác nhận đã chạy hết 1750 phút, tức khoảng 29
giờ. Không cần chạy lại, vì mỗi `run_metadata.json` đã ghi mã băm của từng tệp mã và tệp config lúc chạy. Nếu các
mã băm này khớp tệp trong git ở commit đã ghi, thì phần «dirty» không chạm tới mã đã chạy. Khi đó so được hai khối
trực tiếp.

**Làm thế nào:**

1. Ở gốc repo, chạy lệnh này (Git Bash, khoảng một phút):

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

2. Anh đã chạy ngày 26/11 ra 37 dòng: 24 dòng đầu đều `src=KHOP cfg=KHOP`; một dòng `--- so hai khoi, cung o`, rồi 12 dòng đều `cfg_sinh_du_lieu=GIONG
   rep_seed_n=GIONG tep_ma_khac=dart_icd_v2/simulation.py,experiments/run_v2.py`. Em ra khác thì **dừng, nhắn Minh
   Hiền**, chép dòng khác.
3. Xem hai tệp mã khác nhau giữa hai khối đổi gì:

```bash
git diff d2220130 e08bdbe0 -- dart_icd_v2/simulation.py
```

   Đọc diff, trả lời một câu: phần đổi nằm ở hàm sinh ca bệnh tổng hợp, hay chỉ ở phần rút số ngẫu nhiên U của
   APS/RAPS (DEV-018)? Trích tên hàm và số dòng làm bằng chứng. Với `experiments/run_v2.py`, chạy lệnh tương tự và
   ghi một câu cùng loại.
4. Kết luận (d):
   - Mã và config khớp git, config sinh dữ liệu giống, phần mã khác **không** chạm sinh ca → (d) **PASS**.
   - Có một điều trên sai → (d) **FAIL**, ghi ô nào, tệp nào.
5. Ghi một hạn chế, kể cả khi PASS: khối xác nhận không ghi `PYTHONHASHSEED` (`hashseed=khong_ghi`). Xem
   `docs/knowledge/tri_thuc_bay.md` §7.12. Đây là việc anh đang xử ở WP1, em chỉ ghi lại, không tự sửa. Thêm đúng
   một câu nguồn gốc: dữ liệu mô phỏng phụ thuộc hash seed vì `dart_icd_v2/simulation.py:146` duyệt một
   `frozenset`; ba họ tập không phụ thuộc (D01 v1.3 QĐ27). Không viết gì thêm về cách vá — đang chờ GVHD.
6. Ghi hai tệp mới, giữ nguyên tệp v1.6:
   - `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP3B_BASELINE_REPORT_v1.7.md`: lệnh, 37 dòng đầu ra, câu trả lời bước 3,
     kết luận (d), hạn chế bước 5.
   - `BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP3B_V1_7_CHECK_v1.0.json`: ba khoá `src_cfg_khop` (số ô khớp trên 24),
     `ket_luan_d` (`PASS` hoặc `FAIL`), `han_che` (một câu).

**Nghiệm thu — đạt khi:**

- ☐ Báo cáo có đủ 37 dòng đầu ra, chép nguyên.
- ☐ (d) ghi PASS hoặc FAIL, có trích dòng diff làm bằng chứng; không còn chữ PENDING.
- ☐ Có dòng hạn chế `PYTHONHASHSEED`.
- ☐ Báo cáo v1.6 và `20261109_WP3B_V1_6_CHECK_v1.0.json` không bị sửa: `git status --short BaoCao/TriTam` chỉ ra
  hai tệp mới.

**Nộp:** đẩy hai tệp, nhắn Minh Hiền kết quả (d) trong một dòng.

## Việc 5 — PRISMA v1.2 (D04) · hạn 03/12

**Để làm gì:** v1.1 đếm đúng phần đã vào registry. PRISMA còn cần hai thứ. Một, số bản ghi thô mỗi cơ sở dữ liệu
trả về **trước** khi vào registry. Hai, một kết luận cho mỗi nhóm trùng: hai bản ghi là một bài hay hai bài khác.

**Làm thế nào:**

1. Chép v1.1 thành `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_PRISMA_v1.2.md`. Không sửa v1.1.
2. Đếm số thô theo đợt export. Dán cả lệnh lẫn kết quả vào tệp:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe - <<'EOF'
import collections, glob, json
D = "BaoCao/TriTam/du_lieu/"
for batch in ["20260911_WP2_DATABASE_EXPORTS_v0.3", "20260917_WP2_DATABASE_EXPORTS_v0.4"]:
    hits, runs = collections.Counter(), collections.Counter()
    for x in json.load(open(D + batch + "/search_log.json", encoding="utf-8")):
        runs[(x["database"], x["status"])] += 1
        hits[x["database"]] += x["total_hits"] or 0
    print(batch, dict(hits), dict(runs))
acl = [r for f in sorted(glob.glob(D + "20260923_WP2_ACL_EXPORT_v0.4/Q*_records.json"))
       for r in json.load(open(f, encoding="utf-8"))]
print("ACL v0.4 query occurrences", len(acl))
ris = sum(open(f, encoding="utf-8-sig").read().count("\nER  -")
          for f in glob.glob(D + "20261109_WP2_IEEE_EXPORTS_v1.0/*.ris"))
print("IEEE v1.0 RIS records", ris)
EOF
```

   Anh chạy ngày 26/11 ra: v0.3 PubMed 150, arXiv 470; v0.4 PubMed 41, arXiv 334 (arXiv có 22 truy vấn
   `not_run_rate_limit`, 4 `retrieval_failed`); ACL 6; IEEE 62.
3. Lập bảng: cơ sở dữ liệu · số thô (cộng các đợt) · số lượt nguồn trong registry (lấy từ v1.1: PubMed 172, arXiv
   495, ACL 4, IEEE 59) · chênh lệch. Chênh lệch là số bỏ trước registry. Tìm trong `du_lieu/` log khử trùng giải
   thích được chênh lệch. Có thì dẫn tên tệp. Không có thì ghi «chưa đối soát được», **không đoán** lý do.
4. Ghi rõ dưới bảng: arXiv v0.4 còn 26 truy vấn chưa chạy xong, nên số thô arXiv là số **tối thiểu**.
5. Thêm mục «Mười hai nhóm trùng». Chạy lệnh này, dán cả lệnh lẫn kết quả:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe - <<'EOF'
import collections, csv
r = list(csv.DictReader(open("BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv", encoding="utf-8-sig")))
g = collections.defaultdict(list)
for x in r:
    if x["duplicate_group"]:
        g[x["duplicate_group"]].append(x)
d = {k: v for k, v in g.items() if len(v) > 1}
print(len(d))
for k, v in sorted(d.items()):
    same = len({x["title"].strip().lower() for x in v}) == 1
    print(k, *(x["record_id"] + ":" + x["source_database"] for x in v), "CUNG_TIEU_DE" if same else "KHAC_TIEU_DE")
EOF
```

   Phải ra `12`, rồi 12 dòng, dòng nào cũng một bản arXiv, một bản IEEE Xplore, `CUNG_TIEU_DE`.
6. Viết một câu kết luận chung: 12 nhóm đều là một bài đăng hai nơi (arXiv và IEEE), tiêu đề trùng nguyên văn, nên
   đếm là một công trình. Số 707 công trình đủ điều kiện ở v1.1 đã tính đúng theo cách này. **Không sửa registry.**

**Nghiệm thu — đạt khi:**

- ☐ Có bảng số thô bốn cơ sở dữ liệu, mỗi số khớp đầu ra lệnh bước 2.
- ☐ Có câu «số tối thiểu» cho arXiv.
- ☐ Chênh lệch có nguồn giải thích, hoặc ghi «chưa đối soát được».
- ☐ Mục 12 nhóm có đầu ra lệnh bước 5 và câu kết luận.
- ☐ Số registry (730, 717, 705, 698, 9, 707) không đổi so với v1.1.

**Nộp:** đẩy tệp, nhắn Minh Hiền.

## Việc 6 — Đọc B1, người đọc A · hạn 08/12

**Để làm gì:** tập huấn hai người đọc trên guideline v2.3 (DEV-049: B1 là tập huấn, **không** vào kappa chính).

**Làm thế nào:**

1. Chỉ bắt đầu khi **cả hai** xong: Minh Hiền ghi PASS cho v2.3, và reader_form v1.1 của Minh Hiền đã đẩy
   (`BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py`).
2. Tạo phiếu (50 bài). Đổi `20261201` thành ngày em tạo:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py tao --output BaoCao/TriTam/du_lieu/20261201_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --reader R_A --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

   Phải in «50 ban ghi, 2 ma E, 4 ma U».
3. Đọc **một mình**. Không xem phiếu Minh Hiền, không bàn bài nào tới khi cả hai đã khoá. Mỗi bài ghi một trong ba
   nhãn như Q6 ở trên.
4. `prior_exposure = true` cho cả 30 bài cũ (em đã đọc ngày 23/09). Bài mới ghi theo thực tế.
5. Kiểm:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py kiem BaoCao/TriTam/du_lieu/20261201_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

6. Đọc đủ 50 bài, `kiem` PASS thì khoá:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py khoa BaoCao/TriTam/du_lieu/20261201_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv --log BaoCao/TriTam/du_lieu/20261201_WP2_B1_KHOA_LOG_v1.0.csv
```

**Nghiệm thu — đạt khi:**

- ☐ `kiem` in «KIEM: PASS», «chua doc: 0».
- ☐ `khoa` in «DA KHOA»; em gửi mã sha256 cho Minh Hiền và anh **trước** buổi so.
- ☐ Sau khi khoá không sửa phiếu. Cần sửa thì tệp mới, phiên bản mới.

**Nộp:** phiếu và tệp log trong `BaoCao/TriTam/du_lieu/`; mã sha256 qua Zalo.

## Không được làm

- Không sửa registry v2.2, guideline v2.2, hay bất kỳ tệp đã nộp nào. Sửa thì tệp mới, phiên bản mới. Ngoại lệ duy
  nhất: dòng sai trong mục CHANGELOG 16/11 ở việc 3.
- Không đổi nội dung quy tắc ngoài năm điểm của việc 1.
- Không chạy lại hai khối baseline; không sửa hai thư mục `results/wp3b_*` cũ.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact` của dòng nào.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng chữ «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn Minh Hiền qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30
phút ở một bước thì nhắn ngay, đừng đoán. Việc cần anh quyết (registry, DEV, hạn, phạm vi) thì Minh Hiền chuyển anh.

## Từ khó

| Từ | Nghĩa |
|---|---|
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| DEV-058 | Số anh giữ cho guideline v2.3. Anh ghi khi v2.3 nộp. |
| Rà hình thức | Kiểm câu chữ có rõ, có đủ không; không đổi nội dung quy tắc. |
| B1 | Vòng đọc kép tập huấn, 50 bài. Không tính vào kappa chính (DEV-049). |
| U02 | Mã uncertain «Cần toàn văn». |
| `legacy_seed` | 9 bản ghi lấy từ danh sách cũ, không qua tìm kiếm cơ sở dữ liệu. |
| Nhóm trùng | Các bản ghi cùng một bài, cột `duplicate_group` giống nhau. Đếm là một công trình. |
| Số thô | Số bản ghi một cơ sở dữ liệu trả về cho truy vấn, trước khi khử trùng và vào registry. |
| `git_dirty` | `true` nghĩa là lúc chạy có tệp sửa chưa commit. Chưa chắc mã đã chạy bị đổi; phải so mã băm mới biết. |
| `source_sha256` | Mã băm từng tệp mã lúc chạy, `run_v2.py` tự ghi vào `run_metadata.json`. |
| Fingerprint | Mã băm của đầu vào, chứng minh hai lần chạy dùng cùng đầu vào. |
| SHA-256 | Dấu vân tay của tệp. Đổi một ký tự là ra mã khác. |
