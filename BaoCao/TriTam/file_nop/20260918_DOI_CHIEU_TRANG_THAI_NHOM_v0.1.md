# Đối chiếu trạng thái nhóm trước commit — 18/09/2026

Đọc checkout `e30a231c44a4cab662b40f0438f906823ee79559`, đối chiếu bản làm việc trước ở `72e6098`. Trí Tâm đã giao AI chủ động hoàn thiện phần có thể làm; người dùng kiểm rồi tự commit. Không có cuộc họp, lượt đọc mù hoặc kiểm tay mới được suy ra từ ủy quyền này.

## Quyết định đã có trong nguồn mới

| Mục | Trạng thái đã kiểm | Hành động của Trí Tâm |
|---|---|---|
| DEV-008 | impact ghi được Bá Thành nghiệm thu khoa học ngày 16/09 | Cập nhật báo cáo; giữ điều kiện CP kèm hai rủi ro, không vào G2 |
| DEV-012 | approved_by ghi giữ of-record, không đổi generator; applied_on ghi nhận thành hạn chế | Không trình lại lựa chọn A/B như chưa quyết; không sửa generator, chọn lại gamma hoặc chạy lại lưới |
| DEV-006 | impact vẫn ghi đóng sửa metadata cho lượt sau; không sửa lịch sử | Giữ bằng chứng kiểm metadata đã có; không tự viết lại impact |
| F-01 | Báo cáo tổng hợp của Bá Thành còn chờ đề xuất để ký | Hồ sơ ba tầng v1.1 của Tâm đã có; đồng thuận Hiền không thay chữ ký Bá Thành |
| Randomized U | Chưa thấy quyết định cho phép thay production trong các nguồn đối chiếu | Giữ đề xuất và chẩn đoán A/B, không coi nghiệm thu DEV-008 là duyệt thay U |

Nguồn: [DEVIATION_LOG](../../../governance/DEVIATION_LOG.csv), [hạn chế 11](../../../docs/KNOWN_LIMITATIONS.md), [báo cáo tổng hợp 16/09](../../BaThanh/file_nop/BAOCAO_TONGHOP_2026-09-16.md). Các con số nêu làm lý do nghiệm thu là phát biểu trong nguồn của nhóm; phiên này không chạy lại đánh giá H4.

## Điểm governance chưa đồng bộ — đề xuất để người phụ trách cập nhật

[ARTIFACT_STATUS](../../../governance/ARTIFACT_STATUS.csv), dòng `results/wp3b_confirmatory_20260911`, vẫn có status `complete_pending_scientific_review` và giới hạn `Replacing of-record results before DEV-012 review`. Điều này chậm hơn quyết định DEV-008/012 trong DEVIATION_LOG.

Đề xuất status `complete_scientifically_accepted`; diễn giải giới hạn nên giữ cấm thay of-record theo quyết định DEV-012 ngày 16/09, CP vào G2, kết luận hơn/kém về size giữa CP và dual, và guarantee OOD. Ngày cập nhật phải là ngày người phụ trách thực sự ghi. Đây là đề xuất, **chưa sửa CSV governance**; không sửa lại impact đã duyệt để làm khớp câu chữ.

## Kiểm trước bàn giao

Kiểm v0.2 dừng ở hash ARTIFACT_STATUS vì governance đã đổi trong upstream, không phải dữ liệu thí nghiệm bị sửa. Giữ nguyên receipt v0.2 lịch sử. Kiểm v0.3 đối chiếu từng tệp governance với blob của commit e30a231 và giữ so hash nguồn/raw/lock theo bằng chứng trước; kết quả **passed** tại [receipt mới](../du_lieu/20260918_WEEK01_VERIFICATION_v0.3.json).

Các CSV WP2 không đổi ở phiên này; đề xuất, mã và phê duyệt cũ vẫn giữ. Báo cáo hiện hành là [tuần 01 v1.2](20260919_BAOCAO_TUAN01_TriTam_v1.2.md). Phiếu trình 17/09 và báo cáo v1.1 được giữ như lịch sử, không còn là nguồn trạng thái DEV-008/012 hiện hành.

## Có thể commit gì và còn gì ngoài gói chuẩn bị

Gói phân tích WP3B, dữ liệu xuất, đề xuất sàng lọc, các phiếu bàn giao và báo cáo đã sẵn sàng để người dùng kiểm/commit. Commit lưu sản phẩm này không đồng nghĩa nghiệm thu toàn bộ tuần.

Chưa có: kết quả người dùng xét 640 đề xuất, lượt đọc mù trả về, kiểm tay thật trên tập loại được chốt, chữ ký F-01, quyết định U và cập nhật governance của người phụ trách. Bốn cơ sở dữ liệu thiếu quyền truy cập vẫn được báo thiếu; không tự chuyển thành số 0. Không ghi AI đã hoàn thành công việc của người đọc độc lập hoặc của Bá Thành.
