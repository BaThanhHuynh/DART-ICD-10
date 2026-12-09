# Hướng dẫn việc tiếp theo — Văn Hoàng · v1.7

- **Ngày:** 2026-12-09 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.4
  (`BaoCao/BaThanh/file_nop/20261209_DECISION_AND_DEVIATION_v1.4.md`) mục 2, QĐ32; D01 v1.1 QĐ16; D01 v1.2 QĐ20; DEV-057.
- **Thay v1.6 (05/12).** Anh đã kiểm ba lần nộp ngày 07/12 (`6ceeb98`, `2b41daf`). Việc 4 (kế hoạch thử ca mới)
  **đạt**. Việc 2, 3 **đạt phần lớn**, còn đúng một chỗ: hai URL luật chưa có ngày truy cập. Việc 1 (ký WP8) **chưa
  làm**, đã quá hạn 08/12. Hạn mới cho cả ba việc còn lại: **10/12** (QĐ32, anh ký ngày 09/12).

## Nhận xét bài nộp 07/12

| Việc v1.6 | Tệp | Kết quả | Ghi chú |
|---|---|---|---|
| 1 — ký WP8 v1.1 | — | **Chưa làm** | Dòng 192 vẫn `*(chờ)*`; anh chưa nhận tin nêu lý do. |
| 2 — hồ sơ WP6 v1.3 | `BaoCao/VanHoang/file_nop/20261207_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.3.md` | **Đạt 4/5** | Lệnh grep ra `0`. Tên đề tài «CHƯA CÓ NGUỒN». Hai thông tin đơn vị. Cổng «ĐÓNG». **Còn: dòng 36–38, hai URL vẫn PENDING.** |
| 3 — D07 v1.2 | `…/20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md` | **Đạt phần lớn** | BD017 dòng 38 đúng QĐ20. Còn dòng 57: chưa ký mà không ghi lý do. |
| 3 — D08 v1.2 | `…/20261207_WP6_ETHICS_AND_CASE_PROVENANCE_v1.2.md` | **Đạt phần lớn** | Dẫn đúng WP6 v1.3. Còn dòng 17: «đang chờ Văn Hoàng đối chiếu». |
| 4 — kế hoạch thử ca mới | `…/20261207_WP5_KE_HOACH_THU_CA_MOI_v0.1.md` | **Đạt** | 7 mục; mọi mã trong sổ 15 mã; không câu «đã đồng ý / đã gửi»; lệnh kiểm mục 6 đúng tham số `--du-lieu`. |

**Em làm tốt:** sửa đúng BD017, dẫn đúng số dòng QĐ (anh mở từng dòng), kế hoạch thử ca mới rõ và đúng phạm vi.

**Còn hai thói quen phải bỏ.**

- **Câu «chờ Văn Hoàng…».** Em là người viết, nên câu ngôi thứ ba về chính em là lời công cụ AI chép vào. Câu đúng
  là «Em chưa mở được URL, vì …» hoặc ghi luôn kết quả em đã mở.
- **Tải lên qua trang GitHub.** Hai commit 07/12 vẫn là tải qua web (người commit là `GitHub`). Lần này nộp bằng
  Git Bash (mục «Trước khi bắt đầu»).

## Tóm tắt 30 giây

- **Gấp nhất (10/12, đã trễ):** ký WP8 v1.1, hoặc nhắn anh lý do không ký.
- **Cùng hạn 10/12:** tự mở hai URL luật; ra WP6 v1.4, D08 v1.3, D07 v1.3.
- **Kế hoạch thử ca mới:** xong. Chờ anh và thầy trả lời bốn câu ở mục 7. **Không sinh ca, không liên hệ bác sĩ.**
- **Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`. Không ghi «bác sĩ đã duyệt / đã ký» khi không có tệp chứng minh.**

| # | Việc | v1.6 | Hạn | Đạt khi |
|---|---|---|---|---|
| 1 | Ký WP8 v1.1 | 1 | **10/12** | Dòng 192 có ngày; `git diff` chỉ một dòng |
| 2 | Hai URL luật: WP6 v1.4, D08 v1.3 | 2, 3 | **10/12** | Hai «truy cập DD/MM/2026»; lệnh grep ra `0` |
| 3 | D07 v1.3 (dòng 57) | 3 | **10/12** | Dòng 57 có ngày ký và mã commit, hoặc lý do |
| 4 | Kế hoạch thử ca mới | 4 | — | **Đạt 07/12** |

## Trước khi bắt đầu (5 phút)

1. Mở **Git Bash** ở gốc repo, kéo bản mới:

```bash
git pull
```

2. Kiểm email git có dấu `@`:

```bash
git config user.email
```

3. Kiểm bốn tệp 07/12 đã có:

```bash
ls BaoCao/VanHoang/file_nop/20261207_*.md
```

   Phải in đủ bốn tệp. Thiếu thì **dừng, nhắn anh**.

## Việc 1 — Ký WP8 v1.1 · hạn 10/12

Giữ nguyên các bước của v1.6 việc 1. Tóm lại:

1. Đọc `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 120 (chỉ sửa lời văn, không đổi ngưỡng).
2. Kiểm mọi chỉ số đều đo được từ workbook (`annotations.csv`, `plausibility.csv`, `adjudication.csv`, `debrief.csv`).
3. Tìm dòng:

```bash
grep -n "(chờ)" BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

   Phải ra đúng một dòng, số 192. Thay `*(chờ)*` bằng ngày em ký thật.
4. Không đồng ý thì **không ký**: nhắn anh trước 10/12, ghi rõ chỉ số nào không đo được.

**Nghiệm thu — đạt khi:**

- ☐ `git diff` chỉ đổi đúng dòng 192; hoặc anh đã nhận tin nêu lý do.

**Nộp:** commit `docs(wp8): sign go/no-go rules v1.1 as data QC lead`, push, nhắn anh mã commit.

## Việc 2 — Hai URL luật: WP6 v1.4, D08 v1.3 · hạn 10/12

**Để làm gì:** hồ sơ WP6 đưa phòng khám và thầy đọc. Một câu luật không có ngày truy cập thì người đọc không kiểm lại
được.

**Làm thế nào:**

1. Mở bằng **trình duyệt trên máy em** (không nhờ công cụ AI) hai URL ở WP6 v1.3 dòng 37, 38.
   - Trang hiện đúng số hiệu và tên (Luật 91/2025/QH15; Nghị định 356/2025/NĐ-CP) → giữ URL, ghi «truy cập DD/MM/2026».
   - Trang hiện văn bản khác hoặc lỗi → tìm theo số hiệu trên `vbpl.moj.gov.vn` hoặc `congbao.chinhphu.vn`, chép URL đúng.
2. Chép WP6 v1.3 thành `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md`; dòng 3 ghi «sửa từ
   v1.3 theo nhận xét v1.7». Sửa dòng 36–38 và ô 5 ở dòng 176 theo kết quả bước 1. Không sửa chỗ khác.
3. Chép D08 v1.2 thành `<YYYYMMDD>_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md`. Dẫn WP6 **v1.4**. Viết lại dòng 17: ghi
   kết quả mở URL; giữ các mục còn chờ (phụ lục Thông tư 33/2025/TT-BYT, hai thông tin lưu trữ, cam kết bảo mật).
4. Phòng khám Saigon Healthcare: **giữ nguyên** «CHỜ VĂN BẢN», cổng WP6 «ĐÓNG».

**Nghiệm thu — đạt khi:**

- ☐ Lệnh sau ra `0` cho cả hai tệp (trên WP6 v1.3 ra `2`, D08 v1.2 ra `1`):

```bash
grep -c "chờ Văn Hoàng\|Văn Hoàng xem xét\|PENDING: đối chiếu" BaoCao/VanHoang/file_nop/<WP6 v1.4> BaoCao/VanHoang/file_nop/<D08 v1.3>
```

- ☐ Lệnh sau ra ít nhất `2` (trên WP6 v1.3 ra `0`):

```bash
grep -c "truy cập [0-9][0-9]/[0-9][0-9]/2026" BaoCao/VanHoang/file_nop/<WP6 v1.4>
```

- ☐ Không có câu «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn».

**Nộp:** commit `docs(wp6): dossier v1.4 and D08 v1.3 with law URLs checked`, push.

## Việc 3 — D07 v1.3 · hạn 10/12 (sau việc 1)

1. Chép D07 v1.2 thành `<YYYYMMDD>_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md`; dòng 3 ghi «Thay v1.2 theo nhận xét v1.7».
2. Dòng 57: đã ký thì ghi «Văn Hoàng ký ngày DD/MM, commit `<mã>`»; không ký thì ghi lý do em đã nhắn anh, ngày nhắn.
   Không sửa chỗ khác.

**Nghiệm thu — đạt khi:**

- ☐ Lệnh sau ra `0` (trên D07 v1.2 ra `1`):

```bash
grep -c "chờ Văn Hoàng\|Văn Hoàng xem xét" BaoCao/VanHoang/file_nop/<D07 v1.3>
```

**Nộp:** commit `docs(wp5): D07 v1.3 records WP8 signature`, push, nhắn anh ba mã commit của việc 1, 2, 3.

## Không được làm

- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` của `DEVIATION_LOG.csv`.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.
- Không sửa raw annotation hay tệp đã nộp. Sửa = tệp mới, phiên bản mới.
- Không sinh ca, không làm phiếu, không liên hệ bác sĩ hay phòng khám cho vòng thử mới khi anh chưa quyết.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán.

## Từ khó

| Từ | Nghĩa |
|---|---|
| Ngày truy cập | Ngày em tự mở trang và thấy đúng văn bản; người đọc dựa vào đó để kiểm lại. |
| Cổng WP6 | Điều kiện phải có trước khi lấy ca pilot: văn bản đồng ý của phòng khám và email GVHD trong repo. |
| QĐ20 | Quyết định trong D01 v1.2 duyệt đóng BD017 (K35 `conditional(0)`). |
| DEV-057 | Điểm lệch đổi đường đạo đức: văn bản phòng khám thay cho Hội đồng Đạo đức. |
| `impact` | Cột ghi hệ quả của một điểm lệch; đóng băng lúc duyệt, không sửa. |
| Committer `GitHub` | Dấu hiệu commit được tạo bằng nút tải lên trên trang web, không phải từ máy em. |
