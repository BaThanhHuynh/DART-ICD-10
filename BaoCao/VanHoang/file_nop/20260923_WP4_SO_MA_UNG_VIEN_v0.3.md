# Sổ mã ICD — danh sách ứng viên hợp nhất (CHƯA KHOÁ) v0.3

- **Ngày:** 2026-09-23
- **Người nộp:** Văn Hoàng (Data + Annotation QC)
- **Thay thế:** `20260916_WP4_SO_MA_UNG_VIEN_v0.2.md` (giữ nguyên, không ghi đè)
- **Nộp kèm:** `du_lieu/20260923_WP4_SO_MA_UNG_VIEN_v0.3.csv` (23 mã × 22 cột)
- **Script tái lập:** `du_lieu/20260923_WP4_hop_nhat_so_ma_v0.3.py`

> **Sổ mã vẫn CHƯA KHOÁ.** Tên `WP4_CODEBOOK_v1.0.*` mà mục 3.6 dành cho bản đã
> khoá vẫn đang để trống, đúng như quy ước. Bản này chỉ gộp dữ kiện đã có để hội
> đồng quyết được; nó không tự quyết thay hội đồng và chưa qua bác sĩ duyệt.

---

## 1. Vấn đề bản này sửa

Từ 16/09, cùng 23 mã ứng viên tồn tại ở **hai bảng rời nhau**:

| Bảng | Có gì | Thiếu gì |
|---|---|---|
| `20260910_WP4_CODEBOOK_DRAFT_v0.1.csv` | đủ **10 trường bắt buộc** của mục 3.6, 23/23 dòng đều điền | số liệu audit; không có cột cho hội đồng điền |
| `20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv` | số liệu audit MedicalGraph, số ca bác sĩ, bất đồng, `committee_decision` / `committee_notes` | **không một trường lâm sàng nào** |

Hệ quả thực tế: bảng đưa cho hội đồng chọn mã lại là bảng không có `clinical_scope`,
`inclusion_notes`, `conditional_notes`, `contradiction_notes`, `confusable_codes`.
Hội đồng phải chọn 12–15 mã mà không đọc được phạm vi lâm sàng của từng mã, cũng
không thấy mã nào dễ lẫn với mã nào.

Bản v0.3 nối hai bảng theo `current_code` — khớp **23/23 mã, không dư không thiếu** —
để hội đồng quyết trên một bảng duy nhất.

## 2. Thứ tự cột

1. **Mười trường bắt buộc** (mục 3.6, giữ đúng thứ tự tài liệu nêu): `current_code` ·
   `current_name_vi` · `chapter_block` · `clinical_scope` · `inclusion_notes` ·
   `conditional_notes` · `contradiction_notes` · `confusable_codes` ·
   `medicalgraph_coverage` · `taxonomy_mapping`
2. **Số liệu audit** (từ bảng 16/09): `cluster` · `coverage_level` ·
   `kg_entities_after_remap` · `kg_entities_in_neo4j` · `doctor_cases_total` ·
   `doctor_disagree_cases` · `medicalgraph_gaps` · `selection_rationale`
3. **Cột quyết định:** `shortlist_suggestion` · `committee_decision` ·
   `committee_notes` · `review_status`

## 3. Script không sinh nội dung mới

Mọi ô trong v0.3 đều **sao y** một trong hai bảng gốc. Không có ô nào do trợ lý AI
viết thêm trong lần hợp nhất này. Ba cột hai bảng cùng mô tả một dữ kiện được đối
chiếu trước khi ghi, và **cả ba đều khớp trọn 23 dòng**:

| Đối chiếu | Kết quả |
|---|---|
| `current_name_vi` (10/09) vs `name_vi_4469` (16/09) | khớp 23/23 |
| `chapter_block` hai bảng | khớp 23/23 |
| `shortlist_suggestion` vs `shortlist_suggestion_WP4` | khớp 23/23 |

Nếu có dòng lệch, script **dừng và in ra**, không tự chọn bên nào — mâu thuẫn dữ
kiện là việc của người, không phải của script.

Kết quả chạy 23/09:

```
DAT - da ghi 20260923_WP4_SO_MA_UNG_VIEN_v0.3.csv: 23 dong, 22 cot, 33158 byte
  10 truong bat buoc: dien du 23/23 moi truong
  committee_decision / committee_notes: trong ca 23 dong, cho hoi dong
  doi chieu khop: current_name_vi, chapter_block, shortlist_suggestion
```

## 4. Còn thiếu gì để khoá được sổ mã

| Việc | Trạng thái | Chờ ai |
|---|---|---|
| Hội đồng chọn 12–15 mã trong 23 mã | `committee_decision` **trống cả 23 dòng** | hội đồng |
| Bác sĩ duyệt nội dung lâm sàng | `review_status` cả 23 dòng vẫn ghi «DRAFT v0.1 — trợ lý AI soạn; chờ Văn Hoàng rà, bác sĩ duyệt» | bác sĩ |
| Sửa ánh xạ MedicalGraph | 9 mã có ghi chú «cần sửa ánh xạ», 3 mã «neo nhầm vào mã này» | nhóm dữ liệu |
| Đổi tên thành `WP4_CODEBOOK_v1.0.*` | **chỉ làm sau khi hai việc đầu xong** | Văn Hoàng |

Năm trường lâm sàng trong bản này là **bản nháp do trợ lý AI soạn**, chưa có bác sĩ
nào ký duyệt. Không dùng chúng làm căn cứ lâm sàng cho bất cứ phát biểu nào.

## 5. Dọn tên tệp cùng ngày

Tên `WP4_CODEBOOK_v1.0.csv/.md` trước đây bị một bản nháp chiếm, trong khi mục 3.6
dành riêng tên đó cho bản đã khoá. Đã trả lại tên đó về trạng thái trống:

| Tên cũ | Tên mới |
|---|---|
| `file_nop/WP4_CODEBOOK_v1.0.md` | `file_nop/20260916_WP4_SO_MA_UNG_VIEN_v0.1.md` |
| `file_nop/WP4_CODEBOOK_v1.0.csv` | `du_lieu/20260916_WP4_SO_MA_UNG_VIEN_v0.1.csv` |
| `file_nop/20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv` | `du_lieu/20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv` |
| `file_nop/20260910_WP4_BAOCAO_VanHoang_v0.1` (không có phần mở rộng) | `…_v0.1.md` |
| `file_nop/20260911_WP5_CA_DAO_TAO_THU_GUIDELINE.md` (không có số phiên bản) | `…_GUIDELINE_v0.1.md` |

CSV chuyển sang `du_lieu/` theo mục 5 của tài liệu phân công: báo cáo `.md` nộp ở
`file_nop/`, dữ liệu kèm theo đặt ở `du_lieu/`. Nội dung các tệp bị đổi tên **không
sửa một chữ** — theo quy ước của repo, bản mới khai mình thay thế bản nào, bản cũ để
nguyên. Bốn dòng đường dẫn tương ứng trong `governance/MANIFEST.csv` đã sửa theo, mã
băm giữ nguyên vì byte không đổi.
