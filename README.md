# Tổ chức Đại hội đồng cổ đông thường niên và bất thường

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-shareholders-agm-pack` | **Giấy phép:** MIT

Hướng dẫn lập kế hoạch, chốt danh sách cổ đông, gửi thư mời họp, kiểm tra tư cách cổ đông và soạn thảo bộ văn kiện tổ chức Đại hội đồng cổ đông (ĐHĐCĐ) thường niên hoặc bất thường đúng Luật Doanh nghiệp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tổ chức Đại hội đồng cổ đông thường niên và bất thường** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Công ty Cổ phần tổ chức ĐHĐCĐ thường niên hằng năm (trong thời hạn 04 tháng kể từ ngày kết thúc năm tài chính).
- Cần triệu tập ĐHĐCĐ bất thường để thông qua tăng vốn, thay đổi ngành nghề, bầu bổ sung HĐQT hoặc xử lý các vấn đề khẩn cấp.
- Cần chuẩn bị trọn bộ tài liệu Đại hội: Thông báo mời họp, Giấy ủy quyền, Thể lệ biểu quyết, Biên bản họp và Nghị quyết ĐHĐCĐ.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-shareholders-agm-pack` để thực hiện: Tổ chức Đại hội đồng cổ đông thường niên và bất thường."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tổ chức Đại hội đồng cổ đông thường niên và bất thường."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tổ chức Đại hội đồng cổ đông thường niên và bất thường."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 (Điều 138 đến Điều 152 về Đại hội đồng cổ đông).
- Điều lệ Công ty Cổ phần hiện hành.
- Nghị định 155/2020/NĐ-CP và Quy chế mẫu về quản trị công ty (tham khảo thực hành tốt cho công ty đại chúng và CTCP quy mô lớn).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình Đại hội & Thời gian** | ĐHĐCĐ thường niên hay bất thường; ngày dự kiến tổ chức và địa điểm (hoặc hình thức trực tuyến/kết hợp). |
| **Sổ đăng ký cổ đông** | Danh sách cổ đông, số lượng cổ phần có quyền biểu quyết của từng cổ đông tại ngày chốt danh sách. |
| **Chương trình & Tài liệu trình duyệt** | Các tờ trình (Báo cáo tài chính, phân phối lợi nhuận, thù lao HĐQT/BKS, tăng vốn, sửa Điều lệ...). |
| **Quy định riêng trong Điều lệ** | Thời hạn gửi thông báo mời họp (mặc định 21 ngày trước ngày khai mạc) và tỷ lệ thông qua. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại hình Đại hội & Thời gian": "<ĐHĐCĐ thường niên hay bất thường; ngày dự kiến t>",
  "Sổ đăng ký cổ đông": "<Danh sách cổ đông, số lượng cổ phần có quyền biể>",
  "Chương trình & Tài liệu trình duyệt": "<Các tờ trình (Báo cáo tài chính, phân phối lợi n>",
  "Quy định riêng trong Điều lệ": "<Thời hạn gửi thông báo mời họp (mặc định 21 ngày>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Lập danh sách cổ đông có quyền dự họp và chuẩn bị tài liệu
  - HĐQT ban hành Nghị quyết triệu tập ĐHĐCĐ và chốt Danh sách cổ đông có quyền dự họp không sớm hơn 10 ngày trước ngày gửi thông báo mời họp.
  - Hoàn thiện các Báo cáo và Tờ trình của HĐQT, Ban Giám đốc, Ban kiểm soát.

### Bước 2: Gửi Thông báo mời họp đúng thời hạn 21 ngày
  - Gửi Thông báo mời họp kèm chương trình, phiếu biểu quyết, mẫu ủy quyền và tài liệu (hoặc đường dẫn tải tài liệu) đến tất cả cổ đông chậm nhất 21 ngày trước ngày khai mạc (trừ khi Điều lệ quy định thời hạn dài hơn).
  - Tiếp nhận kiến nghị bổ sung nội dung chương trình của cổ đông/nhóm cổ đông sở hữu từ 5% tổng số cổ phần phổ thông trở lên (nếu có) trước ngày khai mạc ít nhất 03 ngày làm việc.

### Bước 3: Kiểm tra tư cách cổ đông và điều kiện tiến hành họp
  - Thành lập Ban kiểm tra tư cách cổ đông để xác nhận số cổ phần có quyền biểu quyết tham dự trực tiếp hoặc ủy quyền.
  - Xác nhận điều kiện tiến hành họp: Lần 1 cần > 50% tổng số phiếu biểu quyết (nếu không đủ, triệu tập lần 2 trong 30 ngày cần >= 33%, lần 3 trong 20 ngày không phụ thuộc tỷ lệ).

### Bước 4: Điều hành Đại hội, biểu quyết và kiểm phiếu
  - Thông qua Quy chế làm việc, Chương trình đại hội và bầu Chủ tọa (nếu Chủ tịch HĐQT vắng mặt), Ban thư ký, Ban kiểm phiếu.
  - Tiến hành thảo luận, biểu quyết từng vấn đề (lưu ý bầu dồn phiếu nếu bầu thành viên HĐQT/BKS theo Điều 148 LDN) và công bố kết quả kiểm phiếu ngay tại đại hội.

### Bước 5: Hoàn thiện Biên bản họp và Nghị quyết ĐHĐCĐ
  - Lập Biên bản họp và Nghị quyết ĐHĐCĐ; có chữ ký của Chủ tọa và Thư ký (hoặc các cổ đông dự họp nếu Chủ tọa và Thư ký từ chối ký).
  - Gửi Nghị quyết ĐHĐCĐ đến tất cả cổ đông trong vòng 15 ngày kể từ ngày kết thúc cuộc họp (hoặc đăng tải lên website công ty).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn họp ĐHĐCĐ thường niên: Trong vòng 04 tháng kể từ ngày kết thúc năm tài chính (có thể gia hạn nhưng không quá 06 tháng nếu được Cơ quan ĐKKD chấp thuận hoặc theo quy định).
- Mốc thời gian chuẩn: Chốt danh sách <= 10 ngày trước ngày gửi mời họp; Gửi mời họp >= 21 ngày trước ngày khai mạc; Gửi Nghị quyết <= 15 ngày sau khi kết thúc.
- Tỷ lệ thông qua tại cuộc họp (Điều 148 LDN): > 50% tổng số phiếu biểu quyết của tất cả cổ đông dự họp tán thành đối với nghị quyết thông thường; >= 65% đối với các vấn đề trọng yếu (loại cổ phần, thay đổi ngành nghề, tổ chức lại/giải thể, giao dịch tài sản >= 35% tổng tài sản...).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Gửi thông báo mời họp muộn hơn mốc 21 ngày trước ngày khai mạc, tạo căn cứ để cổ đông bất mãn khởi kiện yêu cầu hủy bỏ Nghị quyết ĐHĐCĐ.
- [!] Áp dụng sai phương thức bầu cử (bầu thông thường thay vì bầu dồn phiếu bắt buộc khi bầu thành viên HĐQT/BKS nếu Điều lệ không quy định khác).
- [!] Quên gửi Nghị quyết ĐHĐCĐ cho tất cả cổ đông (kể cả cổ đông vắng mặt) trong vòng 15 ngày sau đại hội.

### Checklist đầu ra bắt buộc
- [ ] Lịch trình đếm ngược (Timeline) chuẩn bị ĐHĐCĐ từ T-35 đến T+15.
- [ ] Bộ mẫu: Thông báo mời họp, Giấy ủy quyền dự họp, Quy chế làm việc và Thể lệ bầu cử.
- [ ] Mẫu Biên bản họp ĐHĐCĐ, Biên bản kiểm phiếu và Nghị quyết ĐHĐCĐ.
- [ ] Checklist kiểm tra điều kiện tiến hành họp (Quorum) và tỷ lệ thông qua từng tờ trình.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-shareholders-agm-pack.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-shareholders-agm-pack` (Windows) hoặc `~/.gemini/config/plugins/ent-shareholders-agm-pack` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-shareholders-agm-pack/` vào `.agents/skills/ent-shareholders-agm-pack` hoặc `.claude/skills/ent-shareholders-agm-pack`.

### Cấu trúc tệp trong Repository
```text
ent-shareholders-agm-pack/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-shareholders-agm-pack/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
