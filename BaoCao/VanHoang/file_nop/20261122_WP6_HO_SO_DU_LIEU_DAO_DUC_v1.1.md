# WP6 — Hồ sơ dữ liệu, đạo đức và quản trị thông tin · Bản chính thức v1.1

- **Ngày lập:** 2026-11-22 · **Phiên bản:** v1.1 (cập nhật từ bản v1.0 ngày 12/11/2026 theo QĐ16, DEV-057 và Hướng dẫn v1.2 ngày 18/11/2026 của Bá Thành).
- **Người chịu trách nhiệm:** Văn Hoàng (Data + Annotation QC) rà soát, hoàn thiện và chuẩn hoá theo phân công; phối hợp cùng Bá Thành (Trưởng nhóm).
- **Thực tế tiếp cận đơn vị phối hợp (QĐ16):** Theo định hướng của giảng viên hướng dẫn, nhóm không gửi thư Hội đồng Đạo đức trong nghiên cứu y sinh học; Phòng khám Đa khoa Saigon Healthcare đồng ý miệng ba điểm làm đơn vị phối hợp; Cổng WP6 duy trì trạng thái ĐÓNG cho tới khi có văn bản chính thức của phòng khám (có số, ngày, chữ ký) nằm trong repo.
- **Nguồn ràng buộc & quy chuẩn:** Hướng dẫn 31/07 §8 (WP6) và §16.1 · `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.6 V6 · Hướng dẫn công việc Văn Hoàng v1.2 ngày 18/11/2026 (Bá Thành).

🔴 **CỔNG CHẶN WP6 (Mục 8.2 Hướng dẫn):** **TRẠNG THÁI HIỆN TẠI: ĐÓNG**.
Tuyệt đối **KHÔNG** nhập ca bệnh nhân thật vào workbook nghiên cứu và **KHÔNG** gửi ca thật cho bác sĩ trước khi có văn bản đồng ý bằng văn bản có số, ngày, chữ ký của Phòng khám Đa khoa Saigon Healthcare nằm trong repo. 20 ca đào tạo WP5 là ca tổng hợp (`is_synthetic = true`), không thuộc phạm vi người thật.

---

## 1. Đề cương nghiên cứu và mục tiêu sử dụng dữ liệu

| Mục | Nội dung | Trạng thái xác thực |
|---|---|---|
| **Tên đề tài** | DART-ICD — Dự đoán tập có kiểm soát rủi ro, nhận biết bất đồng chuyên gia, trên cây phân loại kiểu ICD-10, cho chẩn đoán phân biệt từ mô tả triệu chứng tiếng Việt | **ĐÃ XÁC NHẬN** (Đề cương nghiên cứu, Bá Thành 05/09/2026) |
| **Bản chất nghiên cứu** | Nghiên cứu phương pháp và xây benchmark học máy. Không chẩn đoán bệnh, không thay thế bác sĩ, không mã hoá hồ sơ bệnh án tự động | **ĐÃ XÁC NHẬN** (Theo `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §1.1, 05/09/2026) |
| **Dữ liệu cần thu thập** | Mô tả triệu chứng dạng văn bản (không chứa định danh cá nhân) + Nhãn độc lập của bác sĩ: `A_sup`, `A_cond`, `q_vote`, `q_sup`, cờ `INSUFFICIENT_INFORMATION`, thời gian gán | **ĐÃ XÁC NHẬN** (Theo `docs/ANNOTATION_PROTOCOL_v1.8.md`, 12/11/2026) |
| **Dữ liệu TUYỆT ĐỐI KHÔNG thu thập** | Họ tên, ngày sinh, địa chỉ, số điện thoại, số CCCD, mã bệnh nhân/bệnh án, hình ảnh người bệnh, kết quả xét nghiệm gắn danh tính, nhãn cũ hoặc gợi ý từ MedicalGraph | **ĐÃ XÁC NHẬN** (Theo `governance/DECISION_MINUTES_v1.5.md` QĐ12, 29/09/2026) |
| **Quy mô mẫu** | Đào tạo 20 ca (WP5) · Pilot 100 ca × 3 bác sĩ + panel mở rộng 5–7 chuyên gia cho các ca mơ hồ + test–retest 20–30 ca (WP7) | **ĐÃ XÁC NHẬN** (Theo `BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md`, 10/09/2026) |
| **Đơn vị phối hợp** | Phòng khám Đa khoa Saigon Healthcare (đồng ý miệng làm đơn vị phối hợp) | **CHỜ VĂN BẢN** (Chờ văn bản chính thức có số, ngày, chữ ký theo `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`) |
| **Hội đồng đạo đức (HĐĐĐ)** | Không nộp hồ sơ HĐĐĐ theo QĐ16 và định hướng GVHD; chuyển sang cơ chế văn bản phối hợp của phòng khám | **ĐÃ XÁC NHẬN** (Theo QĐ16, `governance/DEVIATION_LOG.csv` DEV-057 ngày 18/11/2026) |

---

## 2. Căn cứ pháp lý và Quy định bảo vệ dữ liệu cá nhân

### 2.1. Khung pháp lý bắt buộc áp dụng (Đã kiểm tra vbpl.vn ngày 2026-11-22)

1. **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15:**
   - Ngày ban hành: 26/06/2025 · Ngày có hiệu lực: 01/01/2026.
   - Tình trạng: Đã ban hành, có hiệu lực từ 01/01/2026.
   - Nguồn kiểm: vbpl.vn / chinhphu.vn (Kiểm tra ngày 2026-11-22).
2. **Nghị định số 356/2025/NĐ-CP:**
   - Quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ dữ liệu cá nhân (thay thế Nghị định số 13/2023/NĐ-CP).
   - Ngày ban hành: 31/12/2025 · Ngày có hiệu lực: 01/01/2026.
   - Tình trạng: Đã ban hành, có hiệu lực từ 01/01/2026.
   - Nguồn kiểm: vbpl.vn / chinhphu.vn (Kiểm tra ngày 2026-11-22).
3. **Thông tư số 43/2024/TT-BYT của Bộ Y tế:**
   - Quy định về việc thành lập, chức năng, nhiệm vụ, quyền hạn và quy trình hoạt động của Hội đồng đạo đức trong nghiên cứu y sinh học.
   - Ngày ban hành: 12/12/2024 · Ngày có hiệu lực: 01/02/2025 (Chính thức thay thế Thông tư 4/2020/TT-BYT).
   - Tình trạng: Còn hiệu lực.
   - Nguồn kiểm: vbpl.vn (Kiểm tra ngày 2026-11-22).
4. **Thông tư số 4/2020/TT-BYT của Bộ Y tế:**
   - Ban hành 05/03/2020, hiệu lực 15/03/2020.
   - Tình trạng: **Hết hiệu lực** từ ngày 01/02/2025 (bị thay thế bởi Thông tư 43/2024/TT-BYT).
   - Nguồn kiểm: vbpl.vn (Kiểm tra ngày 2026-11-22).
5. **Thông tư số 33/2025/TT-BYT của Bộ Y tế:**
   - Quy định thời hạn lưu trữ hồ sơ, tài liệu ngành y tế (thay thế Thông tư số 53/2017/TT-BYT).
   - Ngày ban hành: 01/07/2025 · Ngày có hiệu lực: 01/07/2025.
   - Tình trạng: Còn hiệu lực.
   - Nguồn kiểm: vbpl.vn (Kiểm tra ngày 2026-11-22).

### 2.2. Năm (05) điểm trọng yếu về Dữ liệu cá nhân theo Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP

Nhóm nghiên cứu rà soát và xác định 5 điểm cốt lõi đối với dữ liệu người tham gia nghiên cứu (ở đây là các bác sĩ gán nhãn D01–D03, ADJ01):

| # | Điểm pháp lý trọng yếu | Cơ chế quản trị của DART-ICD | Trạng thái pháp lý |
|---|---|---|---|
| **1** | **Dữ liệu liên hệ và định danh bác sĩ** | Tách rời hoàn toàn họ tên, email, điện thoại khỏi dữ liệu nghiên cứu; chỉ sử dụng mã ẩn danh D01–D07, ADJ01 trong toàn bộ repo; bảng ghép mã do Trưởng nhóm lưu ngoại tuyến có mật khẩu | **CHỜ XÁC NHẬN** *(Chờ văn bản phòng khám xác nhận cơ chế quản trị)* |
| **2** | **Quyền sử dụng văn bản ca bệnh (Vignette)** | Ca do bác sĩ biên soạn phải có văn bản đồng ý chuyển giao quyền sử dụng cho mục đích nghiên cứu và công bố khoa học; cam kết không sử dụng ca bệnh nhân thật | **CHỜ XÁC NHẬN** *(Chờ ký thoả thuận sử dụng vignette)* |
| **3** | **Quyền rút lại sự đồng ý của người tham gia** | Bác sĩ có quyền rút lại sự đồng ý tham gia nghiên cứu bất kỳ lúc nào; quy định rõ dữ liệu gán nhãn đã phân xử và công bố nặc danh được xử lý thế nào khi có yêu cầu rút | **CHỜ XÁC NHẬN** *(Quy định tại mẫu thư nhưng chưa có văn bản phòng khám)* |
| **4** | **Kho lưu trữ dữ liệu an toàn** | Dữ liệu nghiên cứu pilot không đưa lên dịch vụ đám mây công cộng không có mã hoá; lưu trữ tại máy chủ/kho lưu trữ nội bộ có kiểm soát truy cập định danh | **CHỜ XÁC NHẬN** *(Đang triển khai theo quy chế nội bộ)* |
| **5** | **Thời hạn lưu trữ dữ liệu** | Xác định rõ thời hạn lưu trữ hồ sơ nghiên cứu sau khi nghiệm thu/công bố (theo Thông tư 33/2025/TT-BYT); quy trình tiêu huỷ an toàn khi hết hạn | **CHỜ XÁC NHẬN** *(Chờ thống nhất thời hạn chính thức)* |

### 2.3. Ba (03) nguyên tắc hiểu đúng về thẩm định nghiên cứu y sinh học

Nhóm nghiên cứu ghi nhận và quán triệt 3 nguyên tắc sau:
1. **QĐ16 không gửi thư HĐĐĐ:** Căn cứ hướng dẫn của giảng viên hướng dẫn và QĐ16, đề tài không thu thập ca bệnh nhân thật từ bệnh viện, không can thiệp người bệnh, chỉ nghiên cứu phương pháp trên tình huống giả định (vignette) và dựa trên văn bản phối hợp của Phòng khám Đa khoa Saigon Healthcare.
2. **Không tự kết luận về thẩm định:** Tuyệt đối không viết nghiên cứu có quyết định thẩm định, chấp thuận hay miễn trừ từ Hội đồng Đạo đức ở bất kỳ tệp nào (DEV-057).
3. **Cơ chế văn bản phòng khám:** Giai đoạn thử nghiệm pilot được triển khai trên căn cứ văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare (có số, ngày, chữ ký), không phải quyết định chấp thuận của HĐĐĐ.

---

## 3. Danh mục chín (09) hồ sơ nghiên cứu WP6

Nhóm xây dựng và theo dõi trạng thái của 9 đầu mục hồ sơ:

| STT | Tên tài liệu hồ sơ | Mô tả nội dung | Trạng thái hiện tại |
|:---:|---|---|:---:|
| **1** | **Đề cương nghiên cứu (Research Protocol)** | Đề cương khoa học chi tiết, mục tiêu, phương pháp Conformal Risk Control, tiêu chí đánh giá, cỡ mẫu | **CÓ** *(Bản v1.0, Bá Thành 05/09/2026)* |
| **2** | **Thư mời và Phiếu đồng ý tham gia (Informed Consent)** | Mẫu thư mời tham gia gán nhãn, giải thích mục đích nghiên cứu, cam kết bảo mật và quyền lợi của bác sĩ | **ĐANG SOẠN** |
| **3** | **Tiêu chí chọn ca bệnh (Case Inclusion Criteria)** | Ma trận phân bổ 100 ca theo 15 mã ICD-10, mức độ mơ hồ lâm sàng, ca ngoài sổ mã, ca thiếu thông tin | **CÓ** *(Ma trận Việc 8)* |
| **4** | **Mẫu phiếu gán nhãn (Annotation Ballot)** | Phiếu Excel chuẩn hoá, giao diện gán nhãn độc lập, hệ thống ô KIỂM TRA và các quy tắc kiểm soát logic | **CÓ** *(Phiếu v1.6, Script v1.4)* |
| **5** | **Biện pháp ngăn bệnh án thật, khử định danh & xử lý sự cố** | Quy trình kỹ thuật quét tự động PII, đối chiếu tay 100%, biên bản xử lý khi phát hiện dữ liệu nhạy cảm | **CÓ** *(Mục 1.2 & 2)* |
| **6** | **Quy chế phân quyền truy cập dữ liệu** | Bảng ma trận phân quyền 6 cấp bậc, cơ chế kiểm soát mã ẩn danh, tách biệt vai trò nghiên cứu | **CÓ** *(Mục 3)* |
| **7** | **Quyền sử dụng sản phẩm của người biên soạn ca** | Văn bản thoả thuận bản quyền, cho phép sử dụng các ca bệnh giả định (vignette) vào nghiên cứu và benchmark | **ĐANG SOẠN** |
| **8** | **Kế hoạch công bố và chia sẻ dữ liệu (Data Sharing Plan)** | Bảng quy định danh mục trường dữ liệu được chia sẻ công khai và trường dữ liệu bảo mật nội bộ | **CÓ** *(Mục 6)* |
| **9** | **Quy trình sửa đổi đề cương (Protocol Amendment)** | Quy trình ghi nhận độ lệch (Deviation Log), báo cáo thay đổi cho GVHD và đơn vị phối hợp | **CÓ** *(`governance/DEVIATION_LOG.csv`)* |

---

## 4. Quy trình luân chuyển dữ liệu (Data Flow)

```mermaid
flowchart LR
    S["Nguồn ca tổng hợp<br/>(Bác sĩ biên soạn / Vignette)"] --> D["Khử định danh 100%<br/>+ Quét lọc PII"]
    D --> Q["Kiểm tra QC tiêu chí nhận"]
    Q --> G{"CỔNG WP6<br/>Văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare (số, ngày, chữ ký)<br/>(Hiện tại: ĐÓNG)"}
    G -- "Chưa có văn bản" --> X["DỪNG / KHÔNG THU CA THẬT"]
    G -- "Đã có văn bản ký" --> W["Workbook nghiên cứu Pilot<br/>(Chỉ ca hợp lệ)"]
    W --> A["Gán nhãn mù độc lập<br/>(D01 · D02 · D03)"]
    A --> V["Kiểm tra toàn vẹn tự động<br/>(workbook_check_v1.4)"]
    V --> J["Phân xử độc lập ADJ01<br/>(Giữ nguyên nhãn gốc)"]
    J --> L["Khoá Pilot Dataset v1.0<br/>+ Hash MANIFEST"]
    L --> P["Phân tích thống kê WP8<br/>(Minh Hiền)"]
```

*Trạng thái các bước trên luồng dữ liệu:*
- Khử định danh & QC ca: **CHƯA XÁC NHẬN** (chưa có văn bản quy trình chính thức trong repo).
- Cổng WP6: **CHỜ XÁC NHẬN** (cổng chỉ mở khi có văn bản đồng ý bằng văn bản có số, ngày, chữ ký của Phòng khám Đa khoa Saigon Healthcare nằm trong repo; hiện tại ĐÓNG).
- Phân xử độc lập: **CHƯA XÁC NHẬN** (ADJ01 đồng thuận tham gia theo DEV-041 ngày 16/10/2026; mẫu cam kết tại `BaoCao/BaThanh/file_nop/20261016_WP7_GOI_MOI_ADJ01_v1.0/`; chưa có bản ký chính thức trong repo).

---

## 5. Quy chế phân quyền truy cập và bảo mật danh tính

| Lớp dữ liệu | Trưởng nhóm | Data + QC (Văn Hoàng) | Statistics (Minh Hiền) | Algorithm (Trí Tâm) | Bác sĩ D01–D03 | Bác sĩ ADJ01 | Trạng thái xác thực |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **Dữ liệu bệnh án thật** | — | — | — | — | — | — | **ĐÃ XÁC NHẬN** (Tuyệt đối không thu thập theo QĐ12 ngày 29/09/2026) |
| **Ca vignette đã khử định danh** | R | R/W | R | — | R | R | **ĐÃ XÁC NHẬN** (Theo `governance/DECISION_MINUTES_v1.5.md` QĐ14 ngày 16/10/2026) |
| **Tài liệu Researcher Only / Đáp án** | R | R/W | — | — | — | — | **ĐÃ XÁC NHẬN** (Theo `docs/ANNOTATION_PROTOCOL_v1.8.md` mục 4) |
| **Nhãn gán cá nhân thô (Bất biến)** | R | R | R (sau khoá) | — | W (chỉ của mình) | R | **ĐÃ XÁC NHẬN** (Theo `docs/ANNOTATION_PROTOCOL_v1.8.md` mục 3) |
| **Bảng phân xử cuối cùng** | R | R | R (sau khoá) | — | — | W | **ĐÃ XÁC NHẬN** (Theo `docs/ANNOTATION_PROTOCOL_v1.8.md` mục 5) |
| **Bảng ánh xạ ID ↔ Danh tính thật** | R/W | R | — | — | — | — | **ĐÃ XÁC NHẬN** (Lưu ngoại tuyến ngoài repo theo QĐ12 ngày 29/09/2026) |

*Ghi chú:* Bảng ánh xạ mã ẩn danh ↔ danh tính thật bác sĩ tuyệt đối không đưa vào hệ thống Git, do Trưởng nhóm Bá Thành lưu trữ ngoại tuyến có mã hoá bảo vệ theo QĐ12.

---

## 6. Cam kết bảo mật của người gán nhãn (Mẫu chuẩn)

> **CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAM**  
> **Độc lập – Tự do – Hạnh phúc**  
>  
> **BẢN CAM KẾT BẢO MẬT VÀ TUÂN THỦ ĐẠO ĐỨC NGHIÊN CỨU**  
>  
> Tôi là: `[Họ và tên bác sĩ]`, Chuyên khoa: `[Chuyên khoa]`, Đơn vị công tác: `[Tên cơ sở y tế]`.  
> Tham gia nghiên cứu đề tài DART-ICD với mã định danh chuyên gia: `[D0x / ADJ01]`.  
>  
> Tôi cam kết tuân thủ nghiêm ngặt các điều khoản sau:  
> 1. Chỉ sử dụng dữ liệu và tài liệu được cung cấp cho mục đích gán nhãn nghiên cứu khoa học của đề tài.  
> 2. Tuyệt đối không sao chép, ghi hình, lưu trữ trái phép hoặc phát tán các ca bệnh ra ngoài phạm vi nhóm nghiên cứu.  
> 3. Không tìm cách liên hệ hoặc xác định danh tính đối tượng được mô tả trong tình huống; nếu phát hiện thông tin nhạy cảm còn sót, dừng ngay việc gán nhãn và thông báo cho người phụ trách dữ liệu (Văn Hoàng).  
> 4. Thực hiện việc đánh giá và gán nhãn hoàn toàn **độc lập**, không trao đổi thông tin với các đồng nghiệp khác trước phiên họp thảo luận chung (debrief).  
> 5. Hiểu rõ nhiệm vụ gán nhãn nghiên cứu không phải là hành vi khám chữa bệnh, chẩn đoán xác định hay mã hoá hồ sơ bệnh án phục vụ thanh toán bảo hiểm y tế.  
> 6. Tự giác xoá bỏ toàn bộ các bản sao dữ liệu cục bộ trên máy tính cá nhân ngay sau khi hoàn thành đợt gán nhãn.  
>  
> *Ngày ...... tháng ...... năm 2026*  
> **Người cam kết** *(Ký và ghi rõ họ tên)*

---

## 7. Kế hoạch lưu trữ và Tiêu huỷ dữ liệu (Data Retention)

| Loại dữ liệu | Thời hạn lưu trữ dự kiến | Phương thức tiêu huỷ an toàn | Trách nhiệm giám sát | Trạng thái xác thực |
|---|---|---|---|---|
| **Dữ liệu thô và nhãn gán cá nhân** | 05 năm sau khi công bố bài báo quốc tế chính thức | Xoá an toàn đa tầng trên máy chủ nội bộ; lưu mã băm SHA-256 trên MANIFEST | Trưởng nhóm (Bá Thành) | **CHỜ XÁC NHẬN** *(Chờ thống nhất thời hạn chính thức)* |
| **Bảng ánh xạ mã ẩn danh ↔ Tên thật** | Đến khi hoàn thành toàn bộ nghĩa vụ công bố và cảm ơn | Xoá vĩnh viễn tệp mã hoá ngoại tuyến | Trưởng nhóm (Bá Thành) | **ĐÃ XÁC NHẬN** (Theo `governance/DECISION_MINUTES_v1.5.md` QĐ12 ngày 29/09/2026) |
| **Phiếu Excel trên máy tính bác sĩ** | Ngay khi nộp phiếu và xác nhận toàn vẹn dữ liệu | Bác sĩ tự xoá và xác nhận bằng văn bản qua email | Data + QC (Văn Hoàng) | **CHƯA XÁC NHẬN** *(Chưa có bằng chứng email xác nhận xoá của bác sĩ)* |
| **Workbook trung gian và nhật ký QC** | Cùng thời hạn với dữ liệu nhãn nghiên cứu | Lưu trữ có mã hoá cùng kho dữ liệu chính | Data + QC (Văn Hoàng) | **CHƯA XÁC NHẬN** *(Chưa có biên bản lưu trữ chính thức)* |

---

## 8. Kế hoạch công bố và Chia sẻ dữ liệu cộng đồng (Data Sharing)

| Trường dữ liệu | Chia sẻ công khai (Open Access) | Ghi chú & Điều kiện chia sẻ |
|---|:---:|---|
| `case_id` | **CÓ** | Mã định danh kỹ thuật trong nghiên cứu |
| `narrative` (Mô tả triệu chứng) | **CÓ (Có điều kiện)** | Chỉ công bố đối với ca tổng hợp (synthetic) hoặc ca do bác sĩ biên soạn đã ký chuyển giao bản quyền; không công bố ca bệnh viện |
| `source_type` (Loại nguồn ca) | **CÓ** | Phân loại nguồn phục vụ đánh giá tính hoán đổi (exchangeability) |
| `A_sup`, `A_cond`, `q_vote`, `q_sup` | **CÓ** | Đóng góp khoa học cốt lõi của bộ benchmark DART-ICD |
| Nhãn gán của từng bác sĩ | **CÓ (Ẩn danh)** | Gắn mã D01, D02, D03 để cộng đồng tái lập kết quả Fleiss kappa |
| Danh tính thật của bác sĩ | **KHÔNG** | Tuyệt đối bảo mật; chỉ triân trong phần Acknowledgements nếu được đồng ý |
| `time_spent_sec` (Thời gian gán) | **CÓ (Thống kê gộp)** | Báo cáo trung vị và phân vị, không công khai chi tiết từng phiên |
| `notes` (Ghi chú tự do của bác sĩ) | **KHÔNG** | Giữ nội bộ để phân loại debrief; tránh nguy cơ lộ thông tin ngoài ý muốn |

---

## 9. Tổng hợp trạng thái và Điều kiện mở Cổng WP6

| Điều kiện tiên quyết | Hiện trạng ngày 22/11/2026 | Cơ quan / Người phê duyệt | Hành động tiếp theo |
|---|:---:|---|---|
| **1. Đơn vị phối hợp** | Phòng khám Đa khoa Saigon Healthcare đồng ý miệng ba điểm làm đơn vị phối hợp (QĐ16) | Đại diện Phòng khám Đa khoa Saigon Healthcare | Chờ văn bản chính thức có số, ngày, chữ ký theo `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` |
| **2. Căn cứ triển khai đạo đức** | Triển khai trên căn cứ văn bản đồng ý phối hợp của Phòng khám; không nộp hồ sơ HĐĐĐ theo định hướng của GVHD (QĐ16, DEV-057) | Nhóm nghiên cứu & Phòng khám phối hợp | Thực hiện theo nội dung văn bản phối hợp khi được ký |
| **3. Văn bản đồng ý của Phòng khám** | **CHƯA CÓ** (Hiện chưa có văn bản có số, ngày, chữ ký lưu trong repo) | Người có thẩm quyền của Phòng khám ký và đóng dấu | **CỔNG WP6 DUY TRÌ TRẠNG THÁI: ĐÓNG** |
| **4. Ký cam kết bảo mật chuyên gia** | Mẫu cam kết của ADJ01 tại `BaoCao/BaThanh/file_nop/20261016_WP7_GOI_MOI_ADJ01_v1.0/`; bản ký của D01–D03 chưa có tệp trong repo (**CHƯA XÁC NHẬN**) | Bác sĩ tham gia | Thu bản ký chính thức trước khi giao ca thật |
| **5. Nguồn ca thật cho Pilot** | Đang chuẩn bị thiết kế nguồn ca (Việc 8); chưa thu ca nào | Nhóm nghiên cứu | Nghiêm cấm đưa ca bệnh nhân thật vào hệ thống |
