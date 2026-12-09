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
3. **Viết theo khuôn §3.** Đánh số việc theo **thứ tự nên làm**; đổi số so với bản trước thì thêm cột «vX.Y» giữ số cũ.
4. **Chạy thử mọi lệnh trong hướng dẫn** trên bản sao ở scratchpad (dữ liệu thô bất biến, không chạy trên
   `du_lieu/`). Số in ra phải khớp số ghi trong ô nghiệm thu.
5. **Xuất .docx** (§5). Lệnh phải in `sot 0`.
6. **Ghi nhật ký** `history/YYYY-MM-DD.md`: tệp nào, thay bản nào, phát hiện mới, việc Bá Thành phải làm trước hạn
   (thường là commit + push để thành viên có tệp). Sinh lại `history/CHI_MUC.md`.
7. **Báo Bá Thành:** đường dẫn các tệp, chỗ sửa so với bản trước, việc Bá Thành phải làm. Hỏi commit một lần.

## 3. Khuôn một bản hướng dẫn

```markdown
# Hướng dẫn việc tiếp theo — <Tên> · vX.Y

- **Ngày:** YYYY-MM-DD · **Người viết:** Bá Thành · **Căn cứ:** D01 vX.Y (`<tệp>`) QĐ…, DEV-…
- **Thay vX.Y.** Việc và hạn giữ nguyên / đổi gì. (Có sửa sai của bản trước thì liệt kê ở đây, nói rõ đã chạy thử.)

## Tóm tắt 30 giây
- **Gấp nhất (<hạn>):** … ai đang chờ việc này.
- **Việc chính (<hạn>):** …
- **Sau đó:** …
- **Không đổi <điều cấm quan trọng nhất của người này>.**

| # | Việc | vX.Y | Hạn | Đạt khi |
|---|---|---|---|---|

## Trước khi bắt đầu (5 phút)
1. `git pull`.
2. Lệnh `ls` / `grep -c` kiểm tệp cần đã có — mỗi lệnh một khối `bash`.
3. Kết quả phải ra gì. Thiếu → **dừng, nhắn Bá Thành**, đừng làm trên bản cũ.

## Việc N — <tên ngắn> · hạn DD/MM
**Để làm gì:** một câu, lý do thật (ai dùng kết quả, chặn việc gì).
**Làm thế nào:** các bước đánh số; mỗi lệnh một khối `bash` riêng, ngay sau đó nói lệnh phải in ra gì.
**Nghiệm thu — đạt khi:**
- ☐ điều kiện kiểm được bằng mắt hoặc bằng lệnh (số dòng, chuỗi phải có / phải không có, test xanh).
**Nộp:** tệp nào, tên theo `YYYYMMDD_<WP>_<ARTIFACT>_vX.Y.ext`, để ở đâu, nhắn ai câu gì.

## Không được làm
## Khi vướng
## Từ khó
```

Ba mục cuối gần như cố định:

- **Không được làm:** không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`) · không sửa cột `impact` của
  `DEVIATION_LOG.csv` · không sửa raw annotation / gói đã gửi (sửa = tệp mới) · không ghi «đã được Hội đồng Đạo đức
  thẩm định / chấp thuận / miễn» (DEV-057, `KNOWN_LIMITATIONS.md` mục 12) · không «first / novel / đầu tiên», không
  «clinical coding / chẩn đoán tự động». Thêm điều cấm riêng của người đó (vd. Minh Hiền: không đổi nội dung quy tắc
  guideline; Văn Hoàng: không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`).
- **Khi vướng:** nhắn Bá Thành qua Zalo ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên).
  Kẹt quá 30 phút thì nhắn ngay, đừng đoán.
- **Từ khó:** bảng «Từ | Nghĩa» cho mọi thuật ngữ xuất hiện trong bản (DEV-xxx, `impact`, SHA-256, sổ mã, mẫu số…),
  giải thích bằng lời thường, một câu.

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
- **Thành viên chỉ có những gì đã push.** Mục «Trước khi bắt đầu» luôn có lệnh kiểm tệp; báo Bá Thành commit + push
  trước hạn sớm nhất trong các bản.
