# Sổ mã ICD — danh sách ứng viên (CHƯA KHOÁ) v0.2

**Ngày:** 2026-09-16
**Người soạn:** trợ lý AI, theo yêu cầu của Văn Hoàng phiên này — **chưa qua Văn
Hoàng rà lại nội dung lâm sàng**, cần xác nhận trước khi nộp chính thức.
**Nộp kèm:** `20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv` (23 mã ứng viên, cột
`committee_decision` / `committee_notes` còn trống cho hội đồng điền — **chưa
có mã nào được chọn**)
**Nguồn dữ liệu:** `20260910_WP4_CANDIDATE_CODES_v0.1.csv`,
`20260910_WP4_MEDICALGRAPH_AUDIT_v0.1.csv`, `20260910_WP4_AUDIT_OUTPUT_v0.1.txt`,
`20260910_WP4_AUDIT_PROVENANCE_v0.1.json`. Không dùng dữ liệu ngoài các tệp này.

> **Vì sao tên ghi v0.2, không phải v1.0:** v1.0 dành riêng cho bản sau khi hội
> đồng đã chọn xong 12–15 mã. Bản này chỉ là danh sách ứng viên đã dựng khung —
> chưa qua Văn Hoàng rà nội dung lâm sàng và chưa qua hội đồng — nên không được
> đặt tên như thể đã khoá.

## 1. Việc hội đồng cần làm

Chọn **12–15 mã** trong số 23 mã ứng viên dưới đây. **Trần cứng là 15** — không mở
lên 30–40 mã. Bảng CSV kèm theo (`20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv`) liệt kê
đủ dữ kiện để quyết định; trợ lý AI không tự chọn thay hội đồng. Khi hội đồng
chọn xong, lưu bản kết quả thành `..._WP4_CODEBOOK_v1.0.csv` — tên v1.0 chỉ dùng
cho bản đã khoá.

## 2. Tiêu chí đã dùng để đưa 23 mã vào danh sách ứng viên (theo dữ liệu audit)

Mỗi mã trong 23 mã được đưa vào ứng viên vì ít nhất một trong các lý do sau, ghi
trong cột `selection_rationale` của CSV:
- Xuất hiện nhiều trong bộ nhãn bác sĩ độc lập (n200 + n80 slice, tổng 269 ca có
  đủ 2 nhãn)
- Là một cặp mã hay bị bác sĩ nhầm với nhau (`doctor_disagree_cases` > 0), dùng
  để tạo ca `contradicted`/`conditional` tự nhiên trong 20 ca đào tạo
- Là chẩn đoán phân biệt nguy hiểm cần có mặt trong sổ mã dù ít gặp (K85 viêm tụy
  cấp; N70/N83/O00 ở nhóm đau hố chậu nữ)
- Đối xứng có/không nhiễm trùng để hội đồng thấy rủi ro bất đồng mức mã (K52 ↔
  A09)

## 3. 15 mã được WP4 đề xuất shortlist (`shortlist_suggestion_WP4 = có`)

| Mã | Tên | Chương | Coverage MedicalGraph | Ca bác sĩ (tổng/bất đồng) |
|---|---|---|---|---|
| K21 | Bệnh trào ngược dạ dày-thực quản | K | tốt | 10 / 6 |
| K29 | Viêm dạ dày và tá tràng | K | tốt | 3 / 3 |
| K30 | Khó tiêu chức năng | K | **thiếu** | 0 / 0 |
| K35 | Viêm ruột thừa cấp | K | tốt | 1 / 0 |
| K58 | Hội chứng ruột kích thích | K | tốt | 2 / 1 |
| K59 | Rối loạn chức năng khác của ruột | K | tốt | 1 / 1 |
| K64 | Trĩ và huyết khối tĩnh mạch qua hậu môn | K | chấp nhận được | 3 / 2 |
| K80 | Sỏi mật | K | tốt | 2 / 2 |
| K81 | Viêm túi mật | K | chấp nhận được | 0 / 0 |
| K85 | Viêm tụy cấp | K | tốt | 0 / 0 |
| N10 | Viêm mô kẽ ống thận cấp | N | tốt | 0 / 0 |
| N20 | Sỏi thận và niệu quản | N | tốt | 1 / 1 |
| N30 | Viêm bàng quang | N | tốt | 7 / 6 |
| N70 | Viêm vòi và viêm buồng trứng | N | tốt | 0 / 0 |
| A09 | Viêm dạ dày-ruột... do nhiễm trùng | A | tốt | 5 / 1 |

→ Tập này phủ **3 chương** (A, K, N) — đúng khoảng 2–3 chương mà WP4 yêu cầu.

### Rủi ro hội đồng cần cân nhắc trước khi duyệt nguyên khối 15 mã trên

- **K30 (Khó tiêu chức năng): coverage MedicalGraph = "thiếu"** — audit ghi 0
  thực thể bệnh neo vào mã này trong đồ thị hiện tại, và 0 ca bác sĩ gán. Mã
  được đề xuất vì lý do lâm sàng (chẩn đoán loại trừ, chồng lấn thật với K29/K21
  → tạo bất đồng thực chất), **không phải** vì có dữ liệu neo sẵn. Nếu giữ, cần
  ghi rõ đây là mã "thêm vào vì lý do thiết kế ca", không phải vì đã có nền tảng
  dữ liệu.
- **K81, K85, N10, N70: 0/0 ca bác sĩ.** Bốn mã này được đề xuất dựa trên vai trò
  chẩn đoán phân biệt (K81 phân biệt cơn đau quặn mật; K85 chẩn đoán phân biệt
  nặng của đau thượng vị; N10 là trục supported/conditional rõ nhất với N30; N70
  giao với K35 ở nữ), chứ **chưa có ca thật nào trong 269 ca đã gán nhãn** chạm
  tới các mã này. Không phải lỗi — đây là mã được thêm để đảm bảo tập có ca
  nguy hiểm/phân biệt, nhưng hội đồng nên biết là chưa được thực nghiệm kiểm
  chứng bằng dữ liệu bác sĩ.

## 4. 5 mã "dự phòng" (`shortlist_suggestion_WP4 = dự phòng`) — không tự động vào 15 mã, hội đồng có thể thay vào

| Mã | Tên | Vì sao dự phòng chứ không đưa thẳng vào 15 |
|---|---|---|
| K27 | Loét dạ dày-tá tràng, vị trí không xác định | Coverage MedicalGraph "tốt" nhưng 0 ca bác sĩ; cần để phân biệt loét với viêm (K29), nhưng audit ghi rõ hiện **0 bệnh neo đúng mã**, 4 bệnh đang neo sai cần sửa ánh xạ trước |
| K60 | Rò vùng hậu môn và trực tràng | Coverage MedicalGraph "thiếu" (1 thực thể KG neo vào mã này — "nứt kẽ hậu môn"; 0 ca bác sĩ; gaps ghi "không có triệu chứng âm tính; tên cần đối chiếu 4469"); rationale gốc là "cặp phân biệt kinh điển với trĩ (K64)" — nhưng K64 đã có sẵn trong 15 mã đề xuất, nên vai trò riêng của K60 cần hội đồng cân nhắc thêm |
| N41 | Các bệnh viêm tuyến tiền liệt | Chỉ áp dụng cho nam — sinh ca contradicted theo giới tự nhiên, nhưng 0 ca bác sĩ và là mã hẹp về phạm vi dân số |
| N83 | Biến đổi không viêm của buồng trứng/vòi trứng | Là chẩn đoán phân biệt quan trọng của K35 ở nữ (nang/xoắn buồng trứng); MedicalGraph đang neo sai "u nang buồng trứng" sang Q50.1 — cần sửa ánh xạ trước khi dùng |
| N94 | Đau và tình trạng khác liên quan cơ quan sinh dục nữ | Dễ tạo ca diễn đạt đời thường (đau bụng kinh) nhưng MedicalGraph đang neo sai "thống kinh" sang G40 — cần sửa ánh xạ trước |

## 5. 3 mã KHÔNG đề xuất (`shortlist_suggestion_WP4 = không`) — liệt kê để hội đồng thấy rủi ro, không phải đề xuất đưa vào

| Mã | Tên | Lý do liệt kê dù không đề xuất |
|---|---|---|
| K52 | Viêm dạ dày-ruột và viêm đại tràng khác không nhiễm trùng | Đối xứng có/không nhiễm trùng với A09 — liệt kê để hội đồng thấy **rủi ro bất đồng do mức mã** (không phải bất đồng lâm sàng thật), không phải đề xuất giữ |
| N39 | Biến đổi khác của hệ tiết niệu | Bất đồng bác sĩ N30–N39 rất cao (6/6 ca bất đồng) nhưng ghi chú rõ: N39.0 là mã "không xác định vị trí" — **đây là bất đồng mức mã, không phải bất đồng lâm sàng**, nên không đề xuất đưa thẳng vào sổ mã |
| O00 | Chửa ngoài tử cung | Liệt kê để hội đồng thấy **khoảng trống an toàn**: không có O00 thì ca đau hố chậu ở nữ thiếu phương án nguy hiểm cần loại trừ — nhưng thêm vào nghĩa là **mở sang chương thứ tư** (ngoài A/K/N), vượt phạm vi 2–3 chương mà WP4 quy định |

## 6. Vấn đề còn treo, ngoài phạm vi bảng chọn mã này

- **N73** là mã dễ nhầm (`confusable_codes`) xuất hiện trong ghi chú của một mã
  khác nhưng **không nằm trong 23 mã ứng viên** — hội đồng cần quyết định thêm
  N73 vào ứng viên hay bỏ qua ghi chú đó (không có đủ dữ liệu audit cho N73 để
  đề xuất, vì mã này chưa từng được audit).
- Trong cột `medicalgraph_gaps`, các mã sau có ghi chú **"cần sửa ánh xạ"** (một số
  bệnh của mã này đang bị neo SAI sang mã khác): K27, K35, K52, K58, N10, N39,
  N83, N94, A09.
- Ba mã K29, K59, N20 có loại vấn đề khác — ghi chú **"neo nhầm VÀO mã này"**
  (bệnh của mã KHÁC đang bị gán lộn vào mã này), không cùng loại lỗi với nhóm
  trên nhưng cũng cần rà lại ánh xạ.
- N41 chỉ thiếu triệu chứng âm tính trong audit, không có vấn đề ánh xạ.
- Đáng chú ý: **N30** — mã có bất đồng bác sĩ cao nhất trong 23 mã (7 ca, lệch
  6/7) — lại **không có ghi chú gaps nào** trong audit MedicalGraph. Bất đồng
  của N30 (chủ yếu với N39 và R30, xem `doctor_disagreement_partners`) nhiều
  khả năng là vấn đề ranh giới lâm sàng/mức mã, không phải lỗi ánh xạ đồ thị —
  khác bản chất so với các mã ở trên.
