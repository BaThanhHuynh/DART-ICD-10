# WP6 — Hồ sơ dữ liệu, đạo đức và quản trị thông tin · Bản chính thức v1.0

- **Ngày lập:** 2026-11-12 · **Phiên bản:** v1.0 (chuẩn hoá từ bản dự thảo v0.6 ngày 21/10/2026).
- **Người chịu trách nhiệm:** Văn Hoàng (Data + Annotation QC) rà soát, hoàn thiện và chuẩn hoá theo phân công; phối hợp cùng Bá Thành (Trưởng nhóm).
- **Thực tế tiếp cận HĐĐĐ:** Nhóm chủ động liên hệ gửi thư trực tiếp tới 2–3 Hội đồng đạo đức trong nghiên cứu y sinh học cấp cơ sở phù hợp lĩnh vực (`BaoCao/BaThanh/file_nop/20261105_WP6_THU_HOI_HDDD_v1.0.md`, Bá Thành gửi ngày 05/11/2026); giảng viên hướng dẫn chỉ đóng vai trò hỗ trợ kết nối đầu mối khi cần thiết.
- **Nguồn ràng buộc & quy chuẩn:** Hướng dẫn 31/07 §8 (WP6) và §16.1 · `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.6 V6 · Hướng dẫn công việc Văn Hoàng v1.2 ngày 08/11/2026.

🔴 **CỔNG CHẶN WP6 (Mục 8.2 Hướng dẫn):** **TRẠNG THÁI HIỆN TẠI: ĐÓNG**.
Tuyệt đối **KHÔNG** nhập ca bệnh nhân thật vào workbook nghiên cứu và **KHÔNG** gửi ca thật cho bác sĩ trước khi trạng thái đạo đức, khử định danh và quyền truy cập được phê duyệt và xác nhận **BẰNG VĂN BẢN CÓ SỐ VÀ NGÀY** từ Hội đồng đạo đức có thẩm quyền. 20 ca đào tạo WP5 là ca tổng hợp (`is_synthetic = true`), không thuộc phạm vi người thật.

---

## 1. Đề cương nghiên cứu và mục tiêu sử dụng dữ liệu

| Mục | Nội dung | Trạng thái xác thực |
|---|---|---|
| **Tên đề tài** | DART-ICD — Dự đoán tập có kiểm soát rủi ro, nhận biết bất đồng chuyên gia, trên cây phân loại kiểu ICD-10, cho chẩn đoán phân biệt từ mô tả triệu chứng tiếng Việt | **ĐÃ XÁC NHẬN** (Đề cương nghiên cứu, Bá Thành 05/09/2026) |
| **Bản chất nghiên cứu** | Nghiên cứu phương pháp và xây benchmark học máy. Không chẩn đoán bệnh, không thay thế bác sĩ, không mã hoá hồ sơ bệnh án tự động | **ĐÃ XÁC NHẬN** (Định hướng nhóm §1.1, 05/09/2026) |
| **Dữ liệu cần thu thập** | Mô tả triệu chứng dạng văn bản (không chứa định danh cá nhân) + Nhãn độc lập của bác sĩ: `A_sup`, `A_cond`, `q_vote`, `q_sup`, cờ `INSUFFICIENT_INFORMATION`, thời gian gán | **ĐÃ XÁC NHẬN** (Annotation Protocol v1.8, 12/11/2026) |
| **Dữ liệu TUYỆT ĐỐI KHÔNG thu thập** | Họ tên, ngày sinh, địa chỉ, số điện thoại, số CCCD, mã bệnh nhân/bệnh án, hình ảnh người bệnh, kết quả xét nghiệm gắn danh tính, nhãn cũ hoặc gợi ý từ MedicalGraph | **ĐÃ XÁC NHẬN** (Quy chế bảo mật nhóm QĐ12, 29/09/2026) |
| **Quy mô mẫu** | Đào tạo 20 ca (WP5) · Pilot 100 ca × 3 bác sĩ + panel mở rộng 5–7 chuyên gia cho các ca mơ hồ + test–retest 20–30 ca (WP7) | **ĐÃ XÁC NHẬN** (SAP v1.0, Minh Hiền & Bá Thành 10/09/2026) |
| **Đơn vị chủ trì** | Trường Đại học Giao thông vận tải TP.HCM (hoặc đơn vị phối hợp y khoa theo thoả thuận) | **CHỜ XÁC NHẬN** (Chờ phản hồi thư hỏi HĐĐĐ) |
| **Hội đồng đạo đức (HĐĐĐ)** | Hội đồng Đạo đức trong nghiên cứu y sinh học cấp cơ sở phù hợp lĩnh vực (Đại học Y Dược TP.HCM / ĐH Y khoa Phạm Ngọc Thạch / Bệnh viện đối tác) | **CHỜ XÁC NHẬN** (Chờ văn bản trả lời của các HĐĐĐ theo thư ngày 05/11/2026) |

---

## 2. Căn cứ pháp lý và Quy định bảo vệ dữ liệu cá nhân

### 2.1. Khung pháp lý mới bắt buộc áp dụng
1. **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** và **Nghị định số 356/2025/NĐ-CP** (chính thức có hiệu lực từ ngày 01/01/2026).
2. **Nghị định số 13/2023/NĐ-CP** về bảo vệ dữ liệu cá nhân.
3. **Thông tư số 43/2024/TT-BYT** của Bộ Y tế quy định về tiêu chuẩn, nhiệm vụ, quyền hạn và quy trình hoạt động của Hội đồng đạo đức trong nghiên cứu y sinh học (hiệu lực từ 01/02/2025, thay thế Thông tư 4/2020/TT-BYT).
4. **Thông tư số 33/2025/TT-BYT** về thời hạn lưu trữ hồ sơ tài liệu chuyên môn ngành y tế (hiệu lực từ 01/07/2025).

### 2.2. Năm (05) điểm trọng yếu về Dữ liệu cá nhân theo Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP

Nhóm nghiên cứu rà soát và xác định 5 điểm cốt lõi đối với dữ liệu người tham gia nghiên cứu (ở đây là các bác sĩ gán nhãn D01–D03, ADJ01):

| # | Điểm pháp lý trọng yếu | Cơ chế quản trị của DART-ICD | Trạng thái pháp lý |
|---|---|---|---|
| **1** | **Dữ liệu liên hệ và định danh bác sĩ** | Tách rời hoàn toàn họ tên, email, điện thoại khỏi dữ liệu nghiên cứu; chỉ sử dụng mã ẩn danh D01–D07, ADJ01 trong toàn bộ repo; bảng ghép mã do Trưởng nhóm lưu ngoại tuyến có mật khẩu | **CHỜ XÁC NHẬN** *(Chờ pháp chế / HĐĐĐ xác nhận cách áp dụng)* |
| **2** | **Quyền sử dụng văn bản ca bệnh (Vignette)** | Ca do bác sĩ biên soạn phải có văn bản đồng ý chuyển giao quyền sử dụng cho mục đích nghiên cứu và công bố khoa học; cam kết không sử dụng ca bệnh nhân thật | **CHỜ XÁC NHẬN** *(Chờ pháp chế / HĐĐĐ xác nhận cách áp dụng)* |
| **3** | **Quyền rút lại sự đồng ý của người tham gia** | Bác sĩ có quyền rút lại sự đồng ý tham gia nghiên cứu bất kỳ lúc nào; quy định rõ dữ liệu gán nhãn đã phân xử và công bố nặc danh được xử lý thế nào khi có yêu cầu rút | **CHỜ XÁC NHẬN** *(Chờ pháp chế / HĐĐĐ xác nhận cách áp dụng)* |
| **4** | **Kho lưu trữ dữ liệu an toàn** | Dữ liệu nghiên cứu pilot thật không đưa lên dịch vụ đám mây công cộng không có mã hoá; lưu trữ tại máy chủ/kho lưu trữ nội bộ có kiểm soát truy cập định danh | **CHỜ XÁC NHẬN** *(Chờ pháp chế / HĐĐĐ xác nhận cách áp dụng)* |
| **5** | **Thời hạn lưu trữ dữ liệu** | Xác định rõ thời hạn lưu trữ hồ sơ nghiên cứu sau khi nghiệm thu/công bố (theo quy định của HĐĐĐ và Thông tư 33/2025/TT-BYT); quy trình tiêu huỷ an toàn khi hết hạn | **CHỜ XÁC NHẬN** *(Chờ pháp chế / HĐĐĐ xác nhận cách áp dụng)* |

### 2.3. Ba (03) nguyên tắc hiểu đúng về Thông tư 43/2024/TT-BYT (Điều 4 Khoản 4)

Nhóm nghiên cứu ghi nhận và quán triệt 3 nguyên tắc pháp lý sau:
1. **Không suy ra HĐĐĐ nào cũng bắt buộc phải nhận hồ sơ:** Điều 4 Khoản 4 cho phép tổ chức không có HĐĐĐ cấp cơ sở được sử dụng HĐĐĐ cấp cơ sở phù hợp lĩnh vực của tổ chức khác, nhưng điều này **không tạo ra nghĩa vụ bắt buộc** cho bất kỳ HĐĐĐ bên ngoài nào phải tiếp nhận nếu không có thoả thuận hoặc không đúng thẩm quyền quy định.
2. **Không tự kết luận nghiên cứu được miễn thẩm định:** Việc nghiên cứu chỉ sử dụng văn bản mô tả triệu chứng và không can thiệp người bệnh không đồng nghĩa với việc nhóm được tự ý tuyên bố "miễn thẩm định". Thẩm quyền xác định có cần thẩm định hay không thuộc riêng HĐĐĐ.
3. **Thẩm định rút gọn không phải là miễn trừ thẩm định:** Theo Điều 16 Khoản 6, quy trình thẩm định rút gọn chỉ áp dụng cho nghiên cứu có nguy cơ tối thiểu. Thẩm định rút gọn vẫn là một quy trình thẩm định chính thức của Hội đồng và vẫn phải có Giấy chứng nhận chấp thuận đề cương hợp lệ.

---

## 3. Danh mục chín (09) hồ sơ nghiên cứu WP6

Theo yêu cầu chuẩn mực của Hội đồng đạo đức y sinh, nhóm xây dựng và theo dõi trạng thái của 9 đầu mục hồ sơ:

| STT | Tên tài liệu hồ sơ | Mô tả nội dung | Trạng thái hiện tại |
|:---:|---|---|:---:|
| **1** | **Đề cương nghiên cứu (Research Protocol)** | Đề cương khoa học chi tiết, mục tiêu, phương pháp Conformal Risk Control, tiêu chí đánh giá, cỡ mẫu | **CÓ** *(Bản v1.0)* |
| **2** | **Thư mời và Phiếu đồng ý tham gia (Informed Consent)** | Mẫu thư mời tham gia gán nhãn, giải thích mục đích nghiên cứu, cam kết bảo mật và quyền lợi của bác sĩ | **ĐANG SOẠN** |
| **3** | **Tiêu chí chọn ca bệnh (Case Inclusion Criteria)** | Ma trận phân bổ 100 ca theo 15 mã ICD-10, mức độ mơ hồ lâm sàng, ca ngoài sổ mã, ca thiếu thông tin | **CÓ** *(Ma trận Việc 8)* |
| **4** | **Mẫu phiếu gán nhãn (Annotation Ballot)** | Phiếu Excel chuẩn hoá, giao diện gán nhãn độc lập, hệ thống ô KIỂM TRA và các quy tắc kiểm soát logic | **CÓ** *(Phiếu v1.5, Script v1.9)* |
| **5** | **Biện pháp ngăn bệnh án thật, khử định danh & xử lý sự cố** | Quy trình kỹ thuật quét tự động PII, đối chiếu tay 100%, biên bản xử lý khi phát hiện dữ liệu nhạy cảm | **CÓ** *(Mục 1.2 & 2)* |
| **6** | **Quy chế phân quyền truy cập dữ liệu** | Bảng ma trận phân quyền 6 cấp bậc, cơ chế kiểm soát mã ẩn danh, tách biệt vai trò nghiên cứu | **CÓ** *(Mục 3)* |
| **7** | **Quyền sử dụng sản phẩm của người biên soạn ca** | Văn bản thoả thuận bản quyền, cho phép sử dụng các ca bệnh giả định (vignette) vào nghiên cứu và benchmark | **ĐANG SOẠN** |
| **8** | **Kế hoạch công bố và chia sẻ dữ liệu (Data Sharing Plan)** | Bảng quy định danh mục trường dữ liệu được chia sẻ công khai và trường dữ liệu bảo mật nội bộ | **CÓ** *(Mục 6)* |
| **9** | **Quy trình sửa đổi đề cương (Protocol Amendment)** | Quy trình ghi nhận độ lệch (Deviation Log), báo cáo thay đổi cho HĐĐĐ khi có điều chỉnh thiết kế | **ĐANG SOẠN** |

---

## 4. Quy trình luân chuyển dữ liệu (Data Flow)

```mermaid
flowchart LR
    S["Nguồn ca tổng hợp<br/>(Bác sĩ biên soạn / Vignette)"] --> D["Khử định danh 100%<br/>+ Quét lọc PII"]
    D --> Q["Kiểm tra QC tiêu chí nhận"]
    Q --> G{"CỔNG WP6<br/>Văn bản phê duyệt HĐĐĐ<br/>(Hiện tại: ĐÓNG)"}
    G -- "Chưa có quyết định" --> X["DỪNG / KHÔNG THU CA THẬT"]
    G -- "Đã có văn bản phê duyệt" --> W["Workbook nghiên cứu Pilot<br/>(Chỉ ca hợp lệ)"]
    W --> A["Gán nhãn mù độc lập<br/>(D01 · D02 · D03)"]
    A --> V["Kiểm tra toàn vẹn tự động<br/>(workbook_check_v1.4)"]
    V --> J["Phân xử độc lập ADJ01<br/>(Giữ nguyên nhãn gốc)"]
    J --> L["Khoá Pilot Dataset v1.0<br/>+ Hash MANIFEST"]
    L --> P["Phân tích thống kê WP8<br/>(Minh Hiền)"]
```

*Trạng thái các bước trên luồng dữ liệu:*
- Khử định danh & QC ca: **ĐÃ XÁC NHẬN** (Văn Hoàng phụ trách kỹ thuật).
- Cổng WP6: **CHỜ XÁC NHẬN** (Bá Thành ký mở cổng khi và chỉ khi có quyết định bằng văn bản của HĐĐĐ).
- Phân xử độc lập: **ĐÃ XÁC NHẬN** (`ADJ01` đã chấp thuận tham gia ngày 16/10/2026 theo DEV-041; cam kết bằng văn bản đang hoàn thiện).

---

## 5. Quy chế phân quyền truy cập và bảo mật danh tính

| Lớp dữ liệu | Trưởng nhóm | Data + QC (Văn Hoàng) | Statistics (Minh Hiền) | Algorithm (Trí Tâm) | Bác sĩ D01–D03 | Bác sĩ ADJ01 | Trạng thái xác thực |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **Dữ liệu bệnh án thật** | — | — | — | — | — | — | **ĐÃ XÁC NHẬN** (Không thu thập) |
| **Ca vignette đã khử định danh** | R | R/W | R | — | R | R | **ĐÃ XÁC NHẬN** (Theo QĐ14) |
| **Tài liệu Researcher Only / Đáp án** | R | R/W | — | — | — | — | **ĐÃ XÁC NHẬN** (Bảo mật mù) |
| **Nhãn gán cá nhân thô (Bất biến)** | R | R | R (sau khoá) | — | W (chỉ của mình) | R | **ĐÃ XÁC NHẬN** (Bảo mật chéo) |
| **Bảng phân xử cuối cùng** | R | R | R (sau khoá) | — | — | W | **ĐÃ XÁC NHẬN** (Độc lập) |
| **Bảng ánh xạ ID ↔ Danh tính thật** | R/W | R | — | — | — | — | **ĐÃ XÁC NHẬN** (Lưu ngoài repo) |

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
| **Dữ liệu thô và nhãn gán cá nhân** | 05 năm sau khi công bố bài báo quốc tế chính thức | Xoá an toàn đa tầng trên máy chủ nội bộ; lưu mã băm SHA-256 trên MANIFEST | Trưởng nhóm (Bá Thành) | **CHỜ XÁC NHẬN** *(Chờ HĐĐĐ xác nhận số năm)* |
| **Bảng ánh xạ mã ẩn danh ↔ Tên thật** | Đến khi hoàn thành toàn bộ nghĩa vụ công bố và cảm ơn | Xoá vĩnh viễn tệp mã hoá ngoại tuyến | Trưởng nhóm (Bá Thành) | **ĐÃ XÁC NHẬN** (Theo QĐ12) |
| **Phiếu Excel trên máy tính bác sĩ** | Ngay khi nộp phiếu và xác nhận toàn vẹn dữ liệu | Bác sĩ tự xoá và xác nhận bằng văn bản qua email | Data + QC (Văn Hoàng) | **ĐÃ XÁC NHẬN** (Mục 4 Cam kết) |
| **Workbook trung gian và nhật ký QC** | Cùng thời hạn với dữ liệu nhãn nghiên cứu | Lưu trữ có mã hoá cùng kho dữ liệu chính | Data + QC (Văn Hoàng) | **ĐÃ XÁC NHẬN** |

---

## 8. Kế hoạch công bố và Chia sẻ dữ liệu cộng đồng (Data Sharing)

| Trường dữ liệu | Chia sẻ công khai (Open Access) | Ghi chú & Điều kiện chia sẻ |
|---|:---:|---|
| `case_id` | **CÓ** | Mã định danh kỹ thuật trong nghiên cứu |
| `narrative` (Mô tả triệu chứng) | **CÓ (Có điều kiện)** | Chỉ công bố đối với ca tổng hợp (synthetic) hoặc ca do bác sĩ biên soạn đã ký chuyển giao bản quyền; không công bố ca bệnh viện |
| `source_type` (Loại nguồn ca) | **CÓ** | Phân loại nguồn phục vụ đánh giá tính hoán đổi (exchangeability) |
| `A_sup`, `A_cond`, `q_vote`, `q_sup` | **CÓ** | Đóng góp khoa học cốt lõi của bộ benchmark DART-ICD |
| Nhãn gán của từng bác sĩ | **CÓ (Ẩn danh)** | Gắn mã D01, D02, D03 để cộng đồng tái lập kết quả Fleiss kappa |
| Danh tính thật của bác sĩ | **KHÔNG** | Tuyệt đối bảo mật; chỉ tri ân trong phần Acknowledgements nếu được đồng ý |
| `time_spent_sec` (Thời gian gán) | **CÓ (Thống kê gộp)** | Báo cáo trung vị và phân vị, không công khai chi tiết từng phiên |
| `notes` (Ghi chú tự do của bác sĩ) | **KHÔNG** | Giữ nội bộ để phân loại debrief; tránh nguy cơ lộ thông tin ngoài ý muốn |

---

## 9. Tổng hợp trạng thái và Điều kiện mở Cổng WP6

| Điều kiện tiên quyết | Hiện trạng ngày 12/11/2026 | Cơ quan / Người phê duyệt | Hành động tiếp theo |
|---|:---:|---|---|
| **1. Đơn vị chủ trì và HĐĐĐ tiếp nhận** | Đã gửi thư đề nghị tới 2–3 HĐĐĐ cấp cơ sở ngày 05/11/2026 | Thường trực HĐĐĐ tiếp nhận | Chờ thư trả lời chính thức trước 19/11/2026 |
| **2. Hình thức thẩm định đạo đức** | Đề xuất thẩm định theo quy trình nghiên cứu nguy cơ tối thiểu | Hội đồng đạo đức | Theo hướng dẫn nộp hồ sơ của HĐĐĐ |
| **3. Giấy chứng nhận chấp thuận đề cương** | **CHƯA CÓ** | Chủ tịch HĐĐĐ ký và đóng dấu | **CỔNG WP6 DUY TRÌ TRẠNG THÁI: ĐÓNG** |
| **4. Ký cam kết bảo mật chuyên gia** | ADJ01 và D01–D03 đã đồng thuận qua thư mời | Bác sĩ tham gia | Thu bản ký chính thức trước khi giao ca thật |
| **5. Nguồn ca thật cho Pilot** | Đang chuẩn bị thiết kế nguồn ca (Việc 8); chưa thu ca nào | Nhóm nghiên cứu | Nghiêm cấm đưa ca bệnh nhân thật vào hệ thống |
