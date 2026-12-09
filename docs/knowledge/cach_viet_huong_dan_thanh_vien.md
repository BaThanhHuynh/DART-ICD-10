# Cách viết nhận xét / hướng dẫn việc cho thành viên

> Mở tệp này khi Bá Thành bảo «nhận xét», «soạn hướng dẫn», «giao việc tiếp» cho Minh Hiền, Trí Tâm, Văn Hoàng.
> **Làm luôn theo các bước dưới, không hỏi lại.** Chỉ hỏi khi phải đổi hạn, đổi người làm, hoặc thêm việc mà D01 /
> `DEVIATION_LOG.csv` chưa có quyết định. Khuôn rút từ bản v1.2 ngày 18/11/2026 (Bá Thành duyệt).

## 1. Tệp ra

- `BaoCao/BaThanh/file_nop/huong_dan_thanh_vien/YYYYMMDD_NHAN_XET_<TEN>_vX.Y.md` và `.docx` cùng tên. `<TEN>`: `MINH_HIEN` · `TRI_TAM` ·
  `VAN_HOANG`. Ngày = ngày viết.
- Bản cũ **giữ nguyên**, không sửa đè. Bản mới tăng phiên bản (v1.1 → v1.2) và ghi «Thay vX.Y» ở đầu.
- Chưa được Bá Thành đồng ý thì **không commit, không gửi** (Zalo / email).

## 2. Các bước

1. **Gom căn cứ.** Đọc: bản nhận xét mới nhất của người đó · D01 mới nhất
   (`BaoCao/BaThanh/file_nop/quyet_dinh/*_DECISION_AND_DEVIATION_v*.md`) · `trang_thai_wp.md` · mục «việc còn treo» của tệp
   `history/` mới nhất · `git log --since=<ngày bản trước> -- BaoCao/<Ten>/` và `git status BaoCao/<Ten>/` (bài nộp
   mới có thể chưa lên git).
2. **Kiểm thật từng thứ thành viên nộp.** Chạy lệnh, đọc tệp; không tin dòng tự báo «đã xong». Con số nào ghi vào
   hướng dẫn phải do một lệnh vừa chạy in ra (xem §6).
3. **Viết theo khuôn §3.** Đánh số nhiệm vụ theo **thứ tự nên làm**; cột «vX.Y» giữ số cũ của bản đã gửi.
4. **Chạy thử mọi lệnh trong hướng dẫn** trên bản sao ở scratchpad (dữ liệu thô bất biến, không chạy trên
   `du_lieu/`). Số in ra phải khớp số ghi trong ô nghiệm thu.
5. **Xuất .docx** (§5). Lệnh phải in `sot 0`.
6. **Ghi nhật ký** `history/YYYY-MM-DD.md`: tệp nào, thay bản nào, phát hiện mới, việc Bá Thành phải làm trước hạn
   (thường là commit + push để thành viên có tệp). Sinh lại `history/CHI_MUC.md`.
7. **Báo Bá Thành:** đường dẫn các tệp, chỗ sửa so với bản trước, việc Bá Thành phải làm. Hỏi commit một lần.

## 3. Khuôn một bản hướng dẫn

Khuôn đổi ngày 09/12/2026 theo Bá Thành: bỏ «Trước khi bắt đầu», nhận xét ngắn, gom việc vào «Nhiệm vụ» đánh số,
thay «Từ khó» bằng «Tiêu chí nghiệm thu».

```markdown
# Hướng dẫn việc tiếp theo — <Tên> · vX.Y

- **Ngày:** YYYY-MM-DD · **Người viết:** Bá Thành · **Căn cứ:** D01 vX.Y (`<tệp>`) QĐ…, DEV-…
- **Thay vX.Y.** Việc và hạn giữ nguyên / đổi gì. (Có sửa sai của bản trước thì liệt kê ở đây, nói rõ đã chạy thử.)

## Nhận xét bài đã nộp
- **<Việc vX.Y> — PASS / Đạt / Chưa làm / Làm lại.** Một câu: chỗ đúng hoặc chỗ còn thiếu (tệp, dòng).
- **Làm tốt:** một câu. **Cần sửa:** mỗi lỗi một gạch, nói lỗi và cách đúng.

## Tóm tắt 30 giây
- **Gấp nhất (<hạn>):** … ai đang chờ việc này.
- **Việc chính (<hạn>):** …
- **Không đổi <điều cấm quan trọng nhất của người này>.**

| # | Nhiệm vụ | vX.Y | Hạn |
|---|---|---|---|

## Nhiệm vụ

### 1. <tên ngắn> · hạn DD/MM
**Để làm gì:** một câu, lý do thật (ai dùng kết quả, chặn việc gì).
**Làm thế nào:** các bước đánh số; mỗi lệnh một khối `bash` riêng, ngay sau đó nói lệnh phải in ra gì.
**Nộp:** tệp nào, tên theo `YYYYMMDD_<WP>_<ARTIFACT>_vX.Y.ext`, để ở đâu, nhắn ai câu gì.

### 2. …

## Không được làm
## Khi vướng
## Tiêu chí nghiệm thu
**Nhiệm vụ 1 — đạt khi:**
- ☐ điều kiện kiểm được bằng mắt hoặc bằng lệnh (số dòng, chuỗi phải có / phải không có, test xanh).
```

- **Nhận xét:** gọn nhưng đủ — mỗi bài nộp một gạch (kết quả + lý do), không bảng nhiều cột, không kể lại diễn biến.
  Quyết định ảnh hưởng tới việc của em (QĐ…) nói trong một hai câu, trỏ D01 để đọc đủ.
- **Nhiệm vụ:** số 1, 2, 3… theo thứ tự nên làm; bảng tóm tắt dùng cùng số. Việc đã xong thì không thành nhiệm vụ,
  chỉ nằm ở nhận xét.
- **Tiêu chí nghiệm thu:** gom ô nghiệm thu của mọi nhiệm vụ về đây, nhóm theo số nhiệm vụ. Lệnh kiểm để trong khối
  `bash`, kèm số phải ra (và số ra trên bản cũ, nếu có, để em biết đã sửa đúng chỗ).
- **Thuật ngữ:** không còn bảng «Từ khó»; thuật ngữ mới giải thích ngắn trong ngoặc ngay lần đầu xuất hiện.

Hai mục «Không được làm», «Khi vướng» gần như cố định:

- **Không được làm:** không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`) · không sửa cột `impact` của
  `DEVIATION_LOG.csv` · không sửa raw annotation / gói đã gửi (sửa = tệp mới) · không ghi «đã được Hội đồng Đạo đức
  thẩm định / chấp thuận / miễn» (DEV-057, `KNOWN_LIMITATIONS.md` mục 12) · không «first / novel / đầu tiên», không
  «clinical coding / chẩn đoán tự động». Thêm điều cấm riêng của người đó (vd. Minh Hiền: không đổi nội dung quy tắc
  guideline; Văn Hoàng: không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`).
- **Khi vướng:** nhắn Bá Thành qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên).
  Kẹt quá 30 phút thì nhắn ngay, đừng đoán.

## 4. Giọng văn

- Bá Thành viết cho thành viên: gọi thành viên là «em». Câu ngắn, một ý một câu, bước bắt đầu bằng động từ («Mở…»,
  «Chạy…»).
- Đường dẫn đầy đủ từ gốc repo, trong backtick. Số dòng ghi chính xác (đã `grep -n`), không «khoảng».
- Lệnh dài hoặc script mới: viết đủ mã trong bản để thành viên chép chạy được; tên theo quy ước AGENTS.md §10.
- Không dẫn số từ trí nhớ; số đã khoá thì trỏ nguồn (AGENTS.md §5), không chép.

## 5. Xuất .docx

```bash
uv run --offline --no-project --with python-docx python docs/knowledge/md2docx.py <tệp.md> <tệp.docx>
```

Bộ chuyển hiểu: tiêu đề `#`, gạch đầu dòng (cả dòng xuống hàng), mục đánh số (đánh tay, vì List Number của Word
đánh liền qua các mục), bảng `|`, khối mã, `**đậm**`, `` `mã` ``. Cuối lệnh in `sot N`; N > 0 là còn `**` hoặc
backtick lọt vào chữ thường (thường do thiếu dấu đóng; dòng `sot:` chỉ chỗ) → sửa .md rồi xuất lại. Lệnh trả mã 1
khi N > 0.

## 6. Bẫy đã vấp khi soạn (18/11/2026)

- **Khoá config ≠ cột CSV.** v1.1 bảo thêm cột `out_of_codebook_flag`; thật ra đó là khoá trong config, cột cần là
  `out_of_codebook`. Trước khi bảo «thiếu cột X», `grep` tên đó trong `configs/` và trong mã đọc CSV.
- **Đếm CSV bằng `cut -d,` sai** khi cột ghi chú có dấu phẩy. Đếm bằng `csv.DictReader`.
- **Một con số «thiếu» có thể là hệ quả của lỗi khác.** «3 phiếu không mã chính» biến mất khi đủ cột (thật ra là 3
  phiếu ngoài sổ mã). Sửa nguyên nhân gốc trên bản sao rồi chạy lại trước khi giao việc theo số đó.
- **Thành viên chỉ có những gì đã push.** Báo Bá Thành commit + push trước hạn sớm nhất trong các bản. Đường dẫn
  trong bản phải là đường dẫn hiện tại (09/12 `file_nop/` chia thư mục con — tra `BaoCao/BaThanh/file_nop/README.md`).
