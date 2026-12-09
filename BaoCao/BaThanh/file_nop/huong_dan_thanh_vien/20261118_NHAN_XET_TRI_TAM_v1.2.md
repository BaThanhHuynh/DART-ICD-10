# Hướng dẫn việc tiếp theo — Trí Tâm · v1.2

- **Ngày:** 2026-11-18 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ10, QĐ11, QĐ13, QĐ13b.
- **Thay v1.1.** Việc và hạn giữ nguyên. Bản này chỉ viết lại cho dễ làm: mỗi việc có «để làm gì», các bước, điều
  kiện đạt và chỗ nộp. Số việc đánh theo thứ tự nên làm; cột «v1.1» trong bảng cho biết số cũ.

## Tóm tắt 30 giây

- **Ba việc hạn 20/11:** tệp abstract cho 9 bản ghi `legacy_seed`; chạy lại baseline trên cây git sạch (v1.7); thêm
  mục CHANGELOG ngày 16/11.
- **B1** bắt đầu khi Minh Hiền rà xong guideline v2.2 (hạn 19/11).
- **PRISMA mới** hạn 26/11.
- **Không sửa registry v2.2** — nó đã khoá bằng SHA-256 trong DEV-053.

| # | Việc | v1.1 | Hạn | Đạt khi |
|---|---|---|---|---|
| 1 | Tệp abstract cho 9 `legacy_seed` | 1 | 20/11 | Đủ 9 dòng; SHA-256 registry không đổi |
| 2 | Baseline v1.7 trên cây git sạch | 2 | 20/11 | `git_dirty=false`; có bảng fingerprint; (d) PASS hoặc FAIL |
| 3 | Mục CHANGELOG 16/11 | 5 | 20/11 | Có mục mới, đủ bốn phần, mỗi dòng có số DEV |
| 4 | Đọc kép B1 (người đọc A) | 3 | theo lịch B1 | Phiếu khoá SHA-256 trước khi so |
| 5 | PRISMA mới (D04) | 4 | 26/11 | Mọi số khớp registry v2.2 |

## Trước khi bắt đầu (5 phút)

1. Kéo bản mới nhất về: `git pull`.
2. Kiểm registry v2.2 chưa bị ai sửa:

```bash
sha256sum BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv
```

3. Kết quả phải bắt đầu bằng `6916916c` (như DEV-053). Khác thì **dừng, nhắn Bá Thành**.

## Việc 1 — Tệp abstract cho 9 bản ghi `legacy_seed` · hạn 20/11

**Để làm gì:** 9 bản ghi `legacy_seed` chưa có abstract nên chưa sàng lọc được theo guideline. Bổ sung ở tệp riêng
để không phải sửa registry đã khoá.

**Làm thế nào:**

1. Tạo tệp `BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv`, mã hoá UTF-8, dòng tiêu đề:

```text
record_id,title,abstract,abstract_source,retrieved_on
```

2. Mỗi bản ghi một dòng. Chín `record_id`: WP2-006, WP2-007, WP2-008, WP2-009, WP2-012, WP2-016, WP2-017,
   WP2-018, WP2-019. Cột `title` chép từ registry v2.2 để dễ đối chiếu.
3. Tìm abstract theo DOI, trang nhà xuất bản, PubMed hoặc Semantic Scholar. `abstract_source` ghi DOI hoặc URL;
   `retrieved_on` ghi ngày lấy dạng `2026-11-19`.
4. Không tìm được thì để trống `abstract`, ghi `abstract_source` là `KHONG_TIM_THAY: <những chỗ đã tìm>`.
5. Kiểm lại registry không đổi bằng lệnh ở mục «Trước khi bắt đầu».

**Nghiệm thu — đạt khi:**

- ☐ Tệp có đúng 9 dòng dữ liệu, đúng 9 `record_id` ở trên.
- ☐ Mỗi dòng có abstract kèm nguồn, hoặc ghi rõ không tìm thấy và đã tìm ở đâu.
- ☐ SHA-256 registry v2.2 vẫn bắt đầu `6916916c`.

**Nộp:** đẩy tệp lên repo, nhắn Bá Thành tên tệp.

## Việc 2 — Baseline v1.7 trên cây git sạch · hạn 20/11

**Để làm gì:** kiểm tra (d) «cùng input» đang PENDING vì không chứng minh được hai khối baseline dùng cùng dữ liệu
(hai metadata ghi `git_dirty=true`, không có fingerprint). Chạy lại trên cây sạch và ghi fingerprint thì đóng được (d).

**Làm thế nào:**

1. Dùng một bản clone mới của repo (không dùng thư mục đang có thay đổi chưa commit). Cài môi trường như
   `AGENTS.md` §3:

```bash
.venv/Scripts/python.exe -m pip install -e .
```

2. Ngay trước khi chạy, kiểm cây sạch:

```bash
git status --porcelain
```

   Lệnh phải không in ra gì. Có dòng nào thì dừng, dọn sạch rồi mới chạy.
3. Ghi lại commit đang chạy: `git rev-parse HEAD`.
4. Chạy lại hai khối baseline bằng **đúng script và config em đã dùng ở v1.6**, với hai biến môi trường:
   `PYTHONHASHSEED=0` và `PYTHONIOENCODING=utf-8`.
5. Tính fingerprint từng tệp dữ liệu đầu vào của mỗi khối, theo quy ước CRLF→LF đã dùng ở
   `20261109_WP3B_V1_6_CHECK_v1.0.json` (`hash_convention`):

```bash
sed 's/\r$//' <tệp đầu vào> | sha256sum
```

6. Lập bảng: khối · tệp · SHA-256. Cùng một tệp ở hai khối phải cùng mã → (d) **PASS**. Khác → (d) **FAIL**, ghi
   tệp nào khác.
7. So số chính của lượt chạy mới với v1.6. Lệch thì ghi lệch bao nhiêu; **không sửa v1.6**.
8. Ghi kết quả vào hai tệp mới, giữ nguyên tệp v1.6:
   - `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP3B_BASELINE_REPORT_v1.7.md`
   - `BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP3B_V1_7_CHECK_v1.0.json`, gồm: `git_dirty: false`, commit hash,
     `PYTHONHASHSEED=0`, lệnh `git status --porcelain` đã chạy và kết quả rỗng, bảng fingerprint, kết quả (d).

**Nghiệm thu — đạt khi:**

- ☐ Metadata mới ghi `git_dirty=false` và commit hash.
- ☐ Metadata ghi `PYTHONHASHSEED=0`.
- ☐ Bảng fingerprint đủ mọi tệp đầu vào của cả hai khối.
- ☐ Kiểm tra (d) ghi PASS hoặc FAIL kèm tên tệp và mã; không còn chữ PENDING.
- ☐ Báo cáo v1.6 và `V1_6_CHECK` không bị sửa.

**Nộp:** đẩy hai tệp lên repo, nhắn Bá Thành kết quả (d) trong một dòng.

## Việc 3 — Mục CHANGELOG ngày 16/11 · hạn 20/11

**Để làm gì:** người đọc sau thấy ngay ngày 16/11 đã đổi gì, tách mã · dữ liệu · protocol · kết quả để không nhầm
đổi kết quả với đổi mã.

**Làm thế nào:**

1. Mở `CHANGELOG.md`. Thêm mục mới **ngay trên** mục `## Unreleased — 2026-10-21`. Viết bằng tiếng Anh như các
   mục cũ.
2. Khung để điền (sửa lời cho đúng, giữ số DEV):

```text
## Unreleased — 2026-11-16

### Code and tests

- No change.

### Data

- WP2 master registry v2.2 locked: 726 records, 719 eligible; SHA-256 as recorded in DEV-053.

### Protocol

- WP2 screening guideline v2.2: three rules and one exclusion-code table (MA_LOAI_E v1.0) fixed (DEV-054).
  MA_LY_DO v0.1 retired; file kept.

### Results

- DECISION_WP3 v2.1 wording correction accepted; original sentence kept with an erratum note (DEV-052).
```

3. Kiểm số liệu với dòng DEV tương ứng trong `governance/DEVIATION_LOG.csv` trước khi lưu.

**Nghiệm thu — đạt khi:**

- ☐ Mục mới nằm trên mục 2026-10-21.
- ☐ Đủ bốn phần; phần không đổi ghi `No change.`
- ☐ Mỗi dòng có số DEV.
- ☐ Không sửa mục cũ (`git diff CHANGELOG.md` chỉ có dòng thêm).

**Nộp:** đẩy lên repo, nhắn Bá Thành.

## Việc 4 — Đọc kép B1, người đọc A · theo lịch B1

**Để làm gì:** đo xem hai người đọc độc lập có sàng lọc bài giống nhau không; kết quả này kiểm guideline v2.2.

**Làm thế nào:**

1. Chờ Minh Hiền ghi PASS ở dòng 51 của guideline v2.2. Nếu FAIL thì chờ Bá Thành sửa xong.
2. Lấy mẫu: 30 bài của lượt 13/10 cộng tối đa 20 bài mới từ registry v2.2. Gửi danh sách cho Bá Thành duyệt trước
   khi đọc.
3. Đọc **một mình**. Không xem phiếu của Minh Hiền (người đọc B) cho tới khi cả hai đã khoá phiếu.
4. Mỗi bài ghi include hoặc exclude. Exclude thì ghi đúng một mã trong bảng `MA_LOAI_E v1.0` (E01, E02, U01–U04).
   Bài survey liên quan: ghi include, kèm `[survey]` và định danh bài gốc.
5. Đọc xong: `sha256sum <tệp phiếu của em>`, gửi mã cho Bá Thành **trước** buổi so. Sau đó không sửa phiếu; cần sửa
   thì tạo tệp mới.

**Nghiệm thu — đạt khi:**

- ☐ Mọi bài có quyết định; mọi exclude có một mã trong bảng.
- ☐ Bá Thành nhận mã SHA-256 trước buổi so.
- ☐ SHA-256 của phiếu lúc so trùng mã đã gửi.

**Nộp:** tệp phiếu trong `BaoCao/TriTam/du_lieu/` (tên theo `YYYYMMDD_WP2_B1_PHIEU_DOC_A_v1.0.<ext>`) và mã
SHA-256 qua Zalo.

## Việc 5 — PRISMA mới (D04) · hạn 26/11

**Để làm gì:** sơ đồ PRISMA cho biết bao nhiêu bài vào, bị loại ở đâu, vì sao. Bản mới phải khớp registry v2.2.

**Làm thế nào:**

1. Đếm mọi con số từ registry v2.2 bằng lệnh hoặc script (không đếm tay). Ghi lệnh đã dùng vào tệp PRISMA.
   Số đã chốt để đối chiếu: 726 bản ghi, 719 eligible.
2. Tách hộp «nguồn khác» gồm: 9 bản ghi `legacy_seed` và các bài gốc lấy từ survey mà chưa có trong registry.
3. ACM: nếu thư viện chưa trả lời tới 23/11, thêm dòng hạn chế «chưa truy cập được ACM tới ngày …».
4. Lưu `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_PRISMA_v1.0.md`.

**Nghiệm thu — đạt khi:**

- ☐ Mọi số khớp registry v2.2; có lệnh đếm đi kèm.
- ☐ Hộp «nguồn khác» tách riêng.
- ☐ Có dòng về ACM (đã có hoặc hạn chế).

**Nộp:** đẩy tệp lên, nhắn Bá Thành.

## Không được làm

- Không sửa registry v2.2, phiếu đã khoá hay dữ liệu thô. Cần sửa thì tạo tệp mới, phiên bản mới, xin Bá Thành dòng
  DEV mới.
- Không dùng `MA_LY_DO v0.1` nữa (ngừng từ 16/11). Giữ tệp, không xoá.
- Không dùng chữ «first», «novel», «đầu tiên» cho tới khi WP2 xong.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12).

## Khi vướng

Nhắn Bá Thành qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá
30 phút ở một bước thì nhắn ngay, đừng đoán.

## Từ khó

| Từ | Nghĩa |
|---|---|
| `legacy_seed` | Bài đưa vào registry từ danh sách cũ, không qua lượt tìm kiếm có hệ thống. |
| SHA-256 / fingerprint | Dấu vân tay của tệp. Đổi một ký tự là ra mã khác, nên dùng để chứng minh hai tệp giống hệt nhau. |
| CRLF→LF | Đổi kiểu xuống dòng Windows sang kiểu Unix trước khi tính SHA-256, để cùng nội dung thì cùng mã trên mọi máy. |
| `git_dirty` | `true` nghĩa là lúc chạy có thay đổi chưa commit, nên commit hash không chứng minh được mã đã chạy. |
| `PYTHONHASHSEED=0` | Cố định thứ tự băm của Python để chạy lại ra đúng kết quả cũ. |
| Kiểm tra (d) | Kiểm hai khối baseline dùng cùng dữ liệu đầu vào. |
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| PRISMA | Sơ đồ chuẩn cho tổng quan tài liệu: số bài vào, số bị loại ở từng bước, lý do. |
