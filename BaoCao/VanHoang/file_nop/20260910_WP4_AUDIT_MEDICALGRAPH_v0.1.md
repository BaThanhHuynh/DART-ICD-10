# WP4 — Audit độ phủ MedicalGraph

Ngày: 11/09/2026. Người phụ trách: Văn Hoàng (Data + Annotation QC); trích xuất/tổng hợp hỗ
trợ bởi trợ lý bằng script tái chạy được.

**Mức theo mã** (23 dòng, bảng dưới) và **mức theo bệnh** (63 dòng entity, đề xuất
*keep/move/out/check*, không đưa vào tài liệu này). Đây là kết quả tính toán của script,
**chưa người mã hoá hay bác sĩ nào duyệt**.

Nguồn: `du_lieu/20260910_WP4_MEDICALGRAPH_AUDIT_v0.1.csv`,
`du_lieu/20260910_WP4_MEDICALGRAPH_AUDIT_DETAIL_v0.1.csv`. Băm SHA-256:
`du_lieu/20260910_WP4_AUDIT_PROVENANCE_v0.1.json`.

| Mã | Bệnh neo đúng (sau remap) | Trong Neo4j | Triệu chứng (+/-) | Bác sĩ đồng ý/bất đồng | Cặp nhầm bác sĩ | Độ phủ | Khoảng trống |
|---|---|---|---|---|---|---|---|
| K21 | 3 | 3 | 35/1 | 4/6 | R06×1; R07×1; B37×1; R10×1; R13×1; C15×1 | tốt | — |
| K27 | 4 | 3 | 60/8 | 0/0 | — | tốt | 0 bệnh neo đúng mã trong KG hiện tại; 4 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1/4 bệnh chưa nạp vào Neo4j |
| K29 | 7 | 5 | 73/17 | 0/3 | R10×2; K92×1 | tốt | 4 bệnh neo nhầm VÀO mã này; 2/7 bệnh chưa nạp vào Neo4j |
| K30 | 0 | 0 | 0/0 | 0/0 | — | thiếu | 0 bệnh neo đúng mã trong KG hiện tại |
| K35 | 3 | 2 | 28/2 | 1/0 | — | tốt | 2 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1/3 bệnh chưa nạp vào Neo4j |
| K52 | 1 | 1 | 10/0 | 0/1 | K62×1 | chấp nhận được | 0 bệnh neo đúng mã trong KG hiện tại; 1 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; không có triệu chứng âm tính |
| K58 | 4 | 1 | 50/0 | 1/1 | K59×1 | tốt | 3 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; không có triệu chứng âm tính; 3/4 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6 |
| K59 | 2 | 1 | 28/1 | 0/1 | K58×1 | tốt | 1 bệnh neo nhầm VÀO mã này; 1/2 bệnh chưa nạp vào Neo4j |
| K60 | 1 | 1 | 3/0 | 0/0 | — | thiếu | không có triệu chứng âm tính; tên cần đối chiếu 4469 |
| K64 | 1 | 0 | 8/3 | 1/2 | I84×2 | chấp nhận được | 1/1 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6; tên cần đối chiếu 4469 |
| K80 | 5 | 5 | 35/1 | 0/2 | K74×1; B16×1 | tốt | — |
| K81 | 1 | 1 | 13/1 | 0/0 | — | chấp nhận được | — |
| K85 | 3 | 3 | 14/1 | 0/0 | — | tốt | — |
| N10 | 2 | 1 | 36/0 | 0/0 | — | tốt | 0 bệnh neo đúng mã trong KG hiện tại; 2 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; không có triệu chứng âm tính; 1/2 bệnh chưa nạp vào Neo4j; tên cần đối chiếu 4469 |
| N20 | 2 | 2 | 29/2 | 0/1 | R82×1 | tốt | 1 bệnh neo nhầm VÀO mã này |
| N30 | 2 | 2 | 19/6 | 1/6 | N39×4; R30×2 | tốt | — |
| N39 | 3 | 2 | 39/5 | 0/6 | N30×4; R30×1; R35×1 | tốt | 2 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1/3 bệnh chưa nạp vào Neo4j |
| N41 | 1 | 1 | 17/0 | 0/2 | R31×1; R30×1 | chấp nhận được | không có triệu chứng âm tính |
| N70 | 2 | 1 | 31/0 | 0/0 | — | tốt | không có triệu chứng âm tính; 1/2 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6 |
| N83 | 3 | 3 | 23/3 | 0/0 | — | tốt | 1 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1 bệnh neo nhầm VÀO mã này |
| N94 | 1 | 0 | 9/4 | 0/0 | — | chấp nhận được | 0 bệnh neo đúng mã trong KG hiện tại; 1 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1 bệnh neo nhầm VÀO mã này; 1/1 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6 |
| A09 | 4 | 1 | 44/17 | 4/1 | R19×1 | tốt | 0 bệnh neo đúng mã trong KG hiện tại; 4 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 3/4 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6 |
| O00 | 2 | 1 | 12/3 | 0/0 | — | tốt | 1/2 bệnh chưa nạp vào Neo4j |

**29 đề xuất sửa ánh xạ** (20 move · 6 out · 3 check), 28/29 thuộc 23 mã ứng viên, 1 ngoài
phạm vi (tiêu chảy rota, mã hiện K99.8). **Chưa ai duyệt 29 đề xuất này.**

Cột `icd10_confidence` gốc bị hỏng (mất dấu thập phân) — dùng `conf_json` thay thế, chưa báo
người giữ dữ liệu nguồn.

## Không biết / chưa xác định

- Không có dữ liệu trong tài liệu nguồn về **nội dung chi tiết của 63 dòng audit theo bệnh**
  (mức entity) — chỉ có số lượng và tổng hợp theo mã ở bảng trên. Xem trực tiếp
  `du_lieu/20260910_WP4_MEDICALGRAPH_AUDIT_DETAIL_v0.1.csv` nếu cần từng bệnh cụ thể.
- Không rõ **ai/khi nào sẽ duyệt 29 đề xuất sửa ánh xạ** — tài liệu nguồn chỉ ghi "chưa ai
  duyệt", không nêu người phụ trách hay mốc thời gian.
