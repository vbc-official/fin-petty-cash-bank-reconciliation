# Kiểm soát quỹ tiền mặt và đối chiếu sổ phụ ngân hàng định kỳ

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Kho độc lập:** `vbc-official/fin-petty-cash-bank-reconciliation` | **Giấy phép:** MIT

Thiết lập quy trình kiểm kê quỹ tiền mặt (Petty Cash) và đối chiếu sổ phụ ngân hàng (Bank Reconciliation) định kỳ nhằm phát hiện sớm sai sót hạch toán, gian lận rút ruột quỹ, giao dịch treo và đảm bảo số dư tiền trung thực.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm soát quỹ tiền mặt và đối chiếu sổ phụ ngân hàng định kỳ** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Số dư tiền trên sổ sách kế toán thường xuyên lệch với sao kê ngân hàng hoặc tiền thực tế trong két sắt cuối tháng.
- Doanh nghiệp có nhiều cửa hàng, chi nhánh thu tiền mặt hàng ngày (F&B, bán lẻ) cần kiểm soát thất thoát quỹ.
- Chuẩn bị khóa sổ kế toán tháng/quý hoặc đón đoàn kiểm toán độc lập.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fin-petty-cash-bank-reconciliation` để thực hiện: Kiểm soát quỹ tiền mặt và đối chiếu sổ phụ ngân hàng định kỳ."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm soát quỹ tiền mặt và đối chiếu sổ phụ ngân hàng định kỳ."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm soát quỹ tiền mặt và đối chiếu sổ phụ ngân hàng định kỳ."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 200/2014/TT-BTC (TK 111 Tiền mặt, TK 112 Tiền gửi ngân hàng) và Luật Kế toán 2015 về kiểm kê tài sản.
- Nghị định 222/2013/NĐ-CP và Thông tư 09/2015/TT-BTC về thanh toán bằng tiền mặt và giao dịch tài chính của doanh nghiệp.
- Chuẩn mực kiểm soát nội bộ về đối chiếu độc lập (Independent Bank Reconciliation) và kiểm kê quỹ đột xuất.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Sổ quỹ tiền mặt & Sổ chi tiết TK 111** | Toàn bộ phiếu thu, phiếu chi phát sinh trong kỳ và số dư cuối kỳ trên phần mềm kế toán. |
| **Sổ phụ / Sao kê ngân hàng (Bank Statement)** | Sao kê chi tiết từng giao dịch ghi Nợ/Có của tất cả các tài khoản ngân hàng công ty mở. |
| **Sổ chi tiết TK 112 & Tiền đang chuyển** | Nhật ký hạch toán tiền gửi ngân hàng và các lệnh chuyển tiền cuối kỳ trên phần mềm. |
| **Biên bản kiểm kê quỹ thực tế** | Bảng kê số lượng từng mệnh giá tiền mặt thực tế trong két sắt tại thời điểm chốt kiểm kê. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Sổ quỹ tiền mặt & Sổ chi tiết TK 111": "<Toàn bộ phiếu thu, phiếu chi phát sinh trong kỳ >",
  "Sổ phụ / Sao kê ngân hàng (Bank Statement)": "<Sao kê chi tiết từng giao dịch ghi Nợ/Có của tất>",
  "Sổ chi tiết TK 112 & Tiền đang chuyển": "<Nhật ký hạch toán tiền gửi ngân hàng và các lệnh>",
  "Biên bản kiểm kê quỹ thực tế": "<Bảng kê số lượng từng mệnh giá tiền mặt thực tế >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thực hiện kiểm kê quỹ tiền mặt thực tế (Định kỳ & Đột xuất)
  - Tổ chức kiểm kê tiền mặt tại két sắt vào cuối tháng và kiểm kê đột xuất không báo trước ít nhất 1 lần/quý với sự chứng kiến của Thủ quỹ và Kế toán kiểm soát.
  - Đếm thực tế theo từng mệnh giá, lập Biên bản kiểm kê quỹ (mẫu 08a-TT) có chữ ký đầy đủ và đối chiếu ngay với Sổ quỹ.

### Bước 2: Thiết lập hạn mức tồn quỹ (Imprest System) và quy tắc thu chi tiền mặt
  - Quy định hạn mức tiền mặt tối đa được giữ tại két (ví dụ 20-50 triệu đồng); phần vượt hạn mức phải nộp vào ngân hàng trong ngày hoặc sáng hôm sau.
  - Cấm tuyệt đối việc dùng giấy viết tay tạm ứng không qua phê duyệt (IOU) nằm trong két sắt để thay cho tiền mặt.

### Bước 3: Đối chiếu sổ phụ ngân hàng (Bank Reconciliation) từng tài khoản
  - Tải sao kê ngân hàng cuối tháng (dạng Excel/MT940) và đối chiếu từng dòng giao dịch với sổ chi tiết TK 112.
  - Liệt kê đầy đủ các khoản chênh lệch tạm thời: Tiền đang chuyển cuối tháng (Deposits in transit), Séc/Lệnh chi chưa trừ tiền, Phí ngân hàng/Lãi tiền gửi chưa hạch toán.

### Bước 4: Xử lý chênh lệch, giao dịch treo và điều chỉnh sổ sách
  - Hạch toán bổ sung các khoản phí chuyển khoản, phí duy trì tài khoản, lãi tiền gửi không kỳ hạn và chênh lệch tỷ giá (nếu có tài khoản ngoại tệ).
  - Khoanh vùng ngay các giao dịch lạ trên sao kê (rút tiền không rõ mục đích, chuyển khoản nhầm) hoặc chênh lệch thừa/thiếu quỹ để xác minh trách nhiệm.

### Bước 5: Phân tách quyền hạn và ký duyệt báo cáo đối chiếu
  - Đảm bảo người lập Bảng đối chiếu ngân hàng KHÔNG phải là người giữ token chuyển khoản hay thủ quỹ.
  - Trình Kế toán trưởng/CFO ký duyệt Bảng đối chiếu ngân hàng hàng tháng kèm sao kê gốc lưu hồ sơ.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Số dư Ngân hàng điều chỉnh = Số dư cuối kỳ trên Sao kê + Tiền nộp đang chuyển chưa ghi Có - Lệnh chi đã lập chưa ghi Nợ.
- Số dư Sổ sách điều chỉnh = Số dư TK 112 trên sổ + Lãi ngân hàng/Thu hộ chưa ghi sổ - Phí ngân hàng/Lỗi ghi sổ.
- Bắt buộc: Số dư Ngân hàng điều chỉnh == Số dư Sổ sách điều chỉnh (Chênh lệch = 0).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Để thủ quỹ kiêm luôn kế toán tiền mặt và người đối chiếu sổ phụ, tạo điều kiện cho hành vi chiếm dụng tiền (lapping/kiting) kéo dài nhiều năm.
- [!] Không đối chiếu hàng tháng mà đợi cuối năm mới làm, dẫn đến hàng trăm giao dịch treo không nhớ nổi nội dung.
- [!] Cộng cả các giấy nhận nợ viết tay hoặc hóa đơn chưa thanh toán vào số dư tiền mặt thực tế khi kiểm kê két.

### Checklist đầu ra bắt buộc
- [ ] Biên bản kiểm kê quỹ tiền mặt định kỳ/đột xuất (kèm bảng kê mệnh giá tiền).
- [ ] Bảng đối chiếu Sổ phụ ngân hàng (Bank Reconciliation Statement) cho từng tài khoản với chênh lệch = 0.
- [ ] Bảng theo dõi các khoản giao dịch treo quá 5 ngày làm việc cần xử lý.
- [ ] Quy định hạn mức tồn quỹ tối đa và quy trình nộp tiền mặt về ngân hàng đối với điểm bán.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fin-petty-cash-bank-reconciliation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fin-petty-cash-bank-reconciliation` (Windows) hoặc `~/.gemini/config/plugins/fin-petty-cash-bank-reconciliation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fin-petty-cash-bank-reconciliation/` vào `.agents/skills/fin-petty-cash-bank-reconciliation` hoặc `.claude/skills/fin-petty-cash-bank-reconciliation`.

### Cấu trúc tệp trong Repository
```text
fin-petty-cash-bank-reconciliation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fin-petty-cash-bank-reconciliation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
