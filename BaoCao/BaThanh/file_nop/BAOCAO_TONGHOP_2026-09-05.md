# Báo cáo tổng hợp — 2026-09-05

- **Người viết:** Bá Thành (trưởng nhóm)
- **Kỳ báo cáo:** tuần đầu sau khi phát hành `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md`
- **Khung:** §4.2 của tài liệu phân công (sáu mục bắt buộc)
- **Phạm vi:** phần việc của trưởng nhóm (T1–T4). Ba thành viên chưa nộp báo cáo nào, xem §3.

---

## 1. Đã làm

| Nhiệm vụ | Sản phẩm | Trạng thái |
|---|---|---|
| T1 — gap statement và danh sách claim | `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md` | **Một phần.** Bảng claim khoá xong; định vị bài để ngỏ, chờ ma trận WP2 |
| T2 — quy tắc go/no-go | `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md` | **Xong.** Khoá ngày 2026-09-05, trước mọi dữ liệu pilot |
| T3 — khung manuscript và bảng truy vết | `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md` | **Xong** ở mức v0.1: 8 phần + nguồn số liệu + bảng truy vết |
| T4 — điều phối, tổng hợp, deviation | Tài liệu này + DEV-006, DEV-007 | **Xong kỳ này** |
| Việc nhỏ 1 — số test sai | `README.md`, `CHANGELOG.md` | **Xong.** 30 thành 59, và «7 to 45» thành «7 to 59» |
| Việc nhỏ 2 — số liệu MedicalGraph of-record | `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md` §4 | **Quyết xong** trong phạm vi DART; phần sửa repo MedicalGraph vẫn treo |
| Việc nhỏ 3 — `docs/document/` chưa theo dõi | — | **Không còn tồn tại.** Thư mục đã vào git ở commit `894ab6c`; `git ls-files docs/document` cho 5 tệp |

**Dữ liệu kèm theo:** `BaoCao/BaThanh/du_lieu/` — bảng quyết định 12 ô, so sánh ghép cặp
336 dòng, tham số gamma đã khoá, và log kiểm chứng 59 test. Bảng nguồn và băm SHA-256
của từng tệp: `BaoCao/BaThanh/du_lieu/README.md`.

**Bốn quyết định đã ra trong kỳ này**

1. **Ngưỡng go/no-go** chuyển từ định tính sang số, đọc theo thứ tự G3, G6, G4, G5, G2, G1.
   Thứ tự là một phần của luật: hỏng ở tầng dữ liệu phải chặn trước khi đọc tới dòng kết
   luận thuận lợi.
2. **Trích số liệu MedicalGraph** từ `MedicalGraph/docs/so_lieu_chot.json` (có bám SHA-256), không trích
   bảng trong `README.md` của repo đó.
3. **Định vị bài chưa chốt.** Điều kiện kích hoạt của hai nhánh được ghi ra trước khi nhìn
   thấy ma trận, để tránh việc đọc kết quả rồi mới chọn luật.
4. **Chính sách xuống dòng của repo là LF**, cố định bằng `.gitattributes` (DEV-007).

---

## 2. Cách kiểm chứng

Chạy ngày 2026-09-05 trên nhánh `wp2-wp8-wp11-leader`:

```
.venv/Scripts/python.exe -m unittest discover -s tests
Ran 59 tests in 29.000s

OK
```

```
.venv/Scripts/python.exe governance/generate_manifest.py --check
Manifest matches the tree (280 files).
exit 0
```

Trước khi sửa, lệnh thứ hai trả về **exit 1** và «Manifest is stale: 11 added, 0 removed,
83 changed» trên một cây chưa ai đụng tới. Nguyên nhân và cách xử: §5.

Đối chiếu số của hai tài liệu mới với nguồn:

| Số dùng trong tài liệu | Nguồn đã đối chiếu |
|---|---|
| HNCS có lợi 2/12 ô, hại 0/12 | `docs/DECISION_WP3.md`; `results/confirmatory/decision_table.csv` (12 dòng) |
| κ = 0,4706 mức 3 ký tự, n = 189 | `MedicalGraph/docs/so_lieu_chot.json`, khối `_do_dong_thuan_chuyen_gia.tap_doc_lap_n189` |
| Hit@5 = 6,63% và MRR = 0,0442 (of-record) | cùng tệp trên, khối `he_thong`, mục MedKG-HRR (of-record) |
| Bảng truy vết: commit `8473730`, `8c26976` | `git log --oneline -1 -- results/confirmatory` và `-- results/validation_gamma` |

---

## 3. Chưa làm được

**T1 chưa lên v1.0.** Gap statement cần ma trận tính mới. `governance/ARTIFACT_STATUS.csv`
ghi *Novelty matrix (WP2) — not_started*. Đây là chặn thật, không phải chậm trễ: viết định
vị bài trước khi rà soát tài liệu là làm sai thứ tự.

**Ba thành viên chưa nộp báo cáo nào.** Tính đến hôm nay `BaoCao/TriTam/`,
`BaoCao/MinhHien/` và `BaoCao/VanHoang/` đều rỗng, và cũng chưa có tệp
sản phẩm nào của WP2, WP4, WP5, WP6, WP8-SAP. Tài liệu phân công phát hành 05/09 nên đây là
kỳ đầu tiên; ghi lại để có mốc so sánh cho kỳ sau, không phải để quy trách nhiệm.

**Việc treo ngoài phạm vi repo này.** Cặp Hit@5 = 11,60% và MRR = 0,064 trong
`MedicalGraph/README.md` không khớp bất kỳ khối nào của `so_lieu_chot.json`, kể cả bẫy
fallback đã ghi ở đó (7,18% và 0,0469). Phiên này không sửa repo MedicalGraph. Phải truy xem
đó là lượt chạy nào rồi sửa một trong hai nơi.

---

## 4. Giả định đã dùng

1. **Pilot 100 ca × 3 bác sĩ** là quy mô để đặt ngưỡng WP8, lấy từ H2 của Minh Hiền trong
   tài liệu phân công. Nếu quy mô đổi, mọi ngưỡng tỷ lệ phải tính lại độ rộng CI — ghi
   deviation, đừng giữ nguyên con số.
2. **Ngưỡng ±8 điểm phần trăm** cho vùng chấp nhận CI là ước lượng độ rộng Wilson quanh
   p = 0,20 với n = 100. Minh Hiền xác nhận lại khi viết SAP.
3. **κ trong khoảng [0,35 ; 0,75]** lấy MedicalGraph làm neo. Cây bệnh và sổ mã của
   DART-ICD chưa tồn tại nên đây là kỳ vọng vay mượn, không phải kỳ vọng đo được.
4. **Bảng truy vết dùng `git log`** để suy ra commit của kết quả, vì `run_metadata.json`
   không ghi commit. Cách này chỉ đúng khi mỗi thư mục kết quả được commit đúng một lần —
   xem DEV-006.

---

## 5. Kết quả âm / điều không như mong đợi

**Cổng kiểm tra của WP1 đã hỏng từ trước phiên này.** Bàn giao phiên trước dặn «trước khi
chạy lại bất cứ thứ gì: `generate_manifest.py --check`». Chạy thật trên cây sạch: **exit
1**, 83 tệp báo «changed». Truy ra hai lớp nguyên nhân:

1. `core.autocrlf=true` trên Windows viết CRLF ra working tree, trong khi manifest băm đúng
   byte đã commit. Repo không có `.gitattributes` nên mọi clone Windows đều hỏng cổng này.
2. Bản manifest đã commit **không tự nhất quán**: mục `configs/` băm theo LF, còn
   `results/*.csv` băm theo CRLF. Nghĩa là nó được sinh trên một cây có xuống dòng lẫn lộn,
   và không clone nào verify được, kể cả clone Linux.

Đã xử: `.gitattributes` với quy tắc `text=auto eol=lf`, chuẩn hoá working tree, sinh lại
manifest (280 tệp). **Không tệp nội dung nào đổi** — `git diff` rỗng so với commit trước cho
mọi tệp đã theo dõi; băm mới là băm của đúng byte git vốn đã lưu. Ghi DEV-007.

Bài học đúng loại mà §4.3 của tài liệu phân công nói tới: một cổng kiểm tra không ai chạy
thì không phải cổng. Cổng này được nhắc trong bàn giao, nhưng lần chạy thật đầu tiên là hôm
nay.

**Kết quả âm thứ hai, nhỏ hơn:** bảng truy vết của T3 không lập trọn được từ metadata, phải
suy commit từ lịch sử git. `run_metadata.json` thiếu commit hash và thời gian chạy, trái quy
tắc 14.3 (DEV-006).

**Kết quả âm thứ ba:** ranh giới của G2 sát đúng ngưỡng. HNCS có lợi ở đúng **2/12** ô, tức
chỉ cần một ô mất lợi thế khi WP3-bổ sung thêm baseline là phương pháp chính chuyển sang
Flat dual-risk. Ghi ra trước khi baseline mới chạy.

---

## 6. Đề xuất việc tiếp theo

**Chặn đường tới hạn, làm trước:**

1. **Trí Tâm — WP2 A1/A2/A3.** Ma trận tính mới đang chặn cả T1 lẫn hai phần Introduction và
   Related Work của manuscript. Cần người đọc thứ hai độc lập: trưởng nhóm nhận vai này.
2. **Văn Hoàng — WP4 V1/V2.** 20–25 mã ứng viên và bảng audit độ phủ MedicalGraph. Không có
   sổ mã thì không có pilot; không pilot thì bộ quy tắc go/no-go vừa khoá không có gì để đọc.
3. **Minh Hiền — H1/H2.** SAP và phần power. Xác nhận hoặc bác bỏ ngưỡng ±8 điểm phần trăm
   và quy mô 100 × 3 mà tài liệu go/no-go đang giả định.

**Việc nhỏ, giao kèm:**

4. **Trí Tâm — DEV-006.** Thêm commit hash và thời gian chạy vào `run_metadata.json` khi sửa
   `experiments/run_v2.py` cho WP3-bổ sung. Cùng lúc, không cần lượt chạy riêng.
5. **Cả nhóm.** Chạy `generate_manifest.py --check` **đầu mỗi phiên**, không chỉ trước khi
   chạy lại kết quả. Cổng vừa được sửa xong; để nó hỏng lần nữa mà không ai biết thì việc
   sửa hôm nay vô nghĩa.

**Kỳ báo cáo tiếp theo:** khi có ma trận WP2, hoặc sau 7 ngày, tuỳ cái nào tới trước.
