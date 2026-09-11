# WP4 — Danh sách mã ứng viên (Candidate Codes)

Ngày: 11/09/2026. Người phụ trách: Văn Hoàng (Data + Annotation QC); trích xuất/tổng hợp hỗ
trợ bởi trợ lý bằng script tái chạy được, dữ liệu lấy nguyên từ `du_lieu/20260910_WP4_*.csv/json`.

**Tiêu chí nhiệm vụ:** sổ mã 12–15 mã, trải 2–3 chương.

**Trạng thái đạt tiêu chí: CHƯA ĐẠT.** Đã có 15 mã shortlist đề xuất, đúng phạm vi 2–3
chương (A, K, N) — về hình thức khớp con số 12–15. Nhưng đây vẫn là **đề xuất của trợ lý AI
dựa trên audit**, chưa qua hội đồng chọn và chưa bác sĩ duyệt nội dung lâm sàng. Còn 4 điểm
mở hội đồng chưa quyết (xem file "sổ mã nháp", mục "Còn thiếu"). Sổ mã chưa thể coi là v1.0.

Có 23 mã ứng viên ở mức khởi tạo, không phải 23 mã đã được hội đồng chấp nhận. Cột *Lý do
chọn* ghi ngắn để định hướng đọc, không phải kết luận lâm sàng đã được duyệt. Cột *Ca bác sĩ
(tổng/bất đồng)* là bất đồng **quan sát được** trong 269 ca có đủ 2 nhãn bác sĩ (n200 độc lập
+ n80 slice); "0/0" nghĩa là chưa quan sát được, không có nghĩa không thể xảy ra.

Nguồn: `du_lieu/20260910_WP4_CANDIDATE_CODES_v0.1.csv` (10 cột).

| Mã | Tên (4469) | Chương / Khối | Cụm | Lý do chọn | Shortlist | Độ phủ KG | Ca bác sĩ (tổng/bất đồng) |
|---|---|---|---|---|---|---|---|
| K21 | Bệnh trào ngược dạ dày - thực quản | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng | tiêu hóa trên | Mã gặp nhiều nhất trong bộ nhãn bác sĩ độc lập; hay bị nhầm với mã triệu chứng R06/R07/R10 và với K29 | có | tốt | 10/6 |
| K27 | Loét dạ dày-tá tràng, vị trí không xác định | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng | tiêu hóa trên | Cần để phân biệt loét với viêm (K29); MedicalGraph đang gộp 'loét dạ dày tá tràng' vào K29 | dự phòng | tốt | 0/0 |
| K29 | Viêm dạ dày và tá tràng | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng | tiêu hóa trên | Cặp nhầm K29–R10 trong dữ liệu bác sĩ; MedicalGraph có nhiều bệnh neo vào mã này, gồm cả ánh xạ sai | có | tốt | 3/3 |
| K30 | Khó tiêu chức năng | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng | tiêu hóa trên | Chẩn đoán loại trừ, chồng lấn thật với K29/K21 → tạo bất đồng lâm sàng thực chất | có | thiếu | 0/0 |
| K35 | Viêm ruột thừa cấp | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K35–K38 Bệnh ruột thừa | đau bụng dưới | Trục chẩn đoán phân biệt đau hố chậu phải — giao với N70/N83/N20 | có | tốt | 1/0 |
| K52 | Viêm dạ dày-ruột và viêm đại tràng khác không nhiễm trùng khác | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K50–K52 Viêm ruột và viêm đại tràng không nhiễm trùng | đường ruột | Đối xứng với A09 (không nhiễm trùng / nhiễm trùng); liệt kê để hội đồng thấy rủi ro bất đồng do mức mã | không | chấp nhận được | 1/1 |
| K58 | Hội chứng ruột kích thích | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột | đường ruột | Trục rối loạn chức năng ruột, giao với K59/K30/A09 | có | tốt | 2/1 |
| K59 | Rối loạn chức năng khác của ruột | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột | đường ruột | Cặp nhầm K58–K59 trong dữ liệu bác sĩ | có | tốt | 1/1 |
| K60 | rò vùng hậu môn và trực tràng | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột | hậu môn–trực tràng | Cặp phân biệt kinh điển với trĩ (K64) | dự phòng | thiếu | 0/0 |
| K64 | Trĩ và huyết khối tĩnh mạch qua hậu môn | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột | hậu môn–trực tràng | Cặp nhầm I84/K64 (mã cũ/mới) và K62/K92 trong dữ liệu bác sĩ | có | chấp nhận được | 3/2 |
| K80 | Sỏi mật | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K80–K87 Bệnh túi mật, đường mật và tụy | gan–mật–tụy | Độ phủ KG tốt; cặp đôi với K81/K85 | có | tốt | 2/2 |
| K81 | Viêm túi mật | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K80–K87 Bệnh túi mật, đường mật và tụy | gan–mật–tụy | Phân biệt cơn đau quặn mật với viêm túi mật — cần dữ kiện thời gian và sốt | có | chấp nhận được | 0/0 |
| K85 | Viêm tụy cấp | Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K80–K87 Bệnh túi mật, đường mật và tụy | gan–mật–tụy | Chẩn đoán phân biệt nặng của đau thượng vị; tạo ca conditional tự nhiên | có | tốt | 0/0 |
| N10 | Viêm mô kẽ ống thận cấp | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N10–N16 Bệnh ống thận – mô kẽ | tiết niệu | Cặp N30–N10 là trục supported/conditional rõ nhất của tiết niệu; MedicalGraph neo 'viêm bể thận' sai sang N11.1 | có | tốt | 0/0 |
| N20 | Sỏi thận và niệu quản | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N20–N23 Sỏi tiết niệu | tiết niệu | Độ phủ KG tốt; giao với K35 và N10 | có | tốt | 1/1 |
| N30 | Viêm bàng quang | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N30–N39 Bệnh khác của hệ tiết niệu | tiết niệu | Cặp nhầm nhiều nhất trong dữ liệu bác sĩ là N30–N39 và N30–R30 | có | tốt | 7/6 |
| N39 | Biến đổi khác của hệ tiết niệu | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N30–N39 Bệnh khác của hệ tiết niệu | tiết niệu | Liệt kê để hội đồng thấy rủi ro: N39.0 là mã 'không xác định vị trí' — bất đồng N30–N39 là bất đồng mức mã, không phải lâm sàng | không | tốt | 6/6 |
| N41 | Các bệnh viêm tuyến tiền liệt | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N40–N51 Bệnh cơ quan sinh dục nam | tiết niệu–nam khoa | Chỉ áp dụng cho nam — sinh ca contradicted theo giới một cách tự nhiên | dự phòng | chấp nhận được | 2/2 |
| N70 | Viêm vòi và viêm buồng trứng | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N70–N77 Bệnh viêm cơ quan vùng chậu nữ | phụ khoa | Giao với K35 ở đau hố chậu phải; MedicalGraph có bệnh neo đúng mã | có | tốt | 0/0 |
| N83 | Các biến đổi không do viêm của buồng trứng, vòi trứng và dây chằng rộng | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N80–N98 Bệnh không viêm của đường sinh dục nữ | phụ khoa | Nang/xoắn buồng trứng là chẩn đoán phân biệt quan trọng của K35 ở nữ; MedicalGraph neo 'u nang buồng trứng' sai sang Q50.1 | dự phòng | tốt | 0/0 |
| N94 | Đau và tình trạng khác liên quan đến cơ quan sinh dục nữ và chu kỳ kinh nguyệt | Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N80–N98 Bệnh không viêm của đường sinh dục nữ | phụ khoa | Đau bụng kinh — dễ tạo ca dùng diễn đạt đời thường; MedicalGraph neo 'thống kinh' sai sang G40 | dự phòng | chấp nhận được | 0/0 |
| A09 | Viêm dạ dày - ruột và đại tràng do nguyên nhân nhiễm trùng và chưa xác định được nguồn gốc nhiễm trùng | Chương I — Bệnh nhiễm trùng và ký sinh trùng (A00–B99) / A00–A09 Bệnh nhiễm trùng đường ruột | đường ruột | Tần suất cao trong dữ liệu bác sĩ; là mã duy nhất của chương thứ ba; MedicalGraph rải khái niệm tiêu chảy sang A02/A08/K90/Y53 | có | tốt | 5/1 |
| O00 | Chửa ngoài tử cung | Chương XV — Chửa, đẻ và sau đẻ (O00–O99) / O00–O08 Chửa kết thúc bằng sẩy thai | ngoài 3 chương | Liệt kê để hội đồng thấy khoảng trống an toàn: không có O00 thì ca đau hố chậu ở nữ thiếu phương án nguy hiểm — nhưng thêm vào là mở chương thứ tư | không | tốt | 0/0 |

**Nhóm A — shortlist có bất đồng bác sĩ quan sát được** (9/15 mã): K21, K29, K58, K59, K64,
K80, N20, N30, A09.

**Nhóm B — shortlist chưa có bằng chứng này** (6/15 mã, giữ vì lý do lâm sàng/kỹ thuật khác
— đọc kỹ cột *Lý do chọn*): K30, K35, K81, K85, N10, N70.

Các điểm hội đồng còn phải quyết liên quan trực tiếp tới danh sách này (loại R/Z, ngoại lệ
K30, giữ/bỏ N39, quy tắc N70 vs N73) được liệt kê đầy đủ trong file "sổ mã nháp" cùng đợt,
mục "Còn thiếu".
