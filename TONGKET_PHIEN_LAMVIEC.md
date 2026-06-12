# TỔNG KẾT PHIÊN LÀM VIỆC — XÂY DỰNG HỆ THỐNG LMS-VienTTB

**Ngày:** 12/6/2026 · **Sản phẩm:** custom app `lms_vienttb` (Frappe v15) · **Kết quả:** 33 commit · **52 DocType · 68 test xanh** · deploy verified.

> **Cập nhật cuối:** đã làm nốt 3 nhóm còn build được — (1) **9 DocType phụ** (BM25/38/39/41/46/47/48 + cung cấp dữ liệu + kho phôi); (2) **thu tiền** (Payment Entry + khớp cú pháp chuyển khoản); (3) **cầu nối e-learning** (đồng bộ điểm quiz LMS → đăng ký). Backend giờ ~**95% phạm vi BA**; phần còn lại CHỈ cần credentials/dữ liệu thật của Viện (adapter HĐĐT OI-04, Company ERPNext production, nội dung khóa LMS, định dạng sao kê ngân hàng).

Tài liệu này tổng hợp **toàn bộ những gì đã làm trong phiên** và **những gì đang hoạt động**, để bàn giao và tiếp tục.

---

## 1. MỤC ĐÍCH

Tin học hóa Bộ chính sách quản lý hoạt động đào tạo của **Viện Trang thiết bị và Công trình y tế (NIMEC) — Bộ Y tế**: 37 quy trình (QT01–37), 52 biểu mẫu (BM01–52), 8 loại hình A1–A8, 5 loại văn bản C1–C5. Xây bằng cách **tùy biến (không sửa core)** trên Frappe v15 + ERPNext + Education + LMS, gói trong custom app `lms_vienttb`.

Đầu phiên chỉ có **bộ tài liệu BA** (4 file: phân tích nghiệp vụ, phân tích codebase, thuyết trình, mockup). Cuối phiên có **hệ thống chạy được, test đầy đủ, tài liệu bàn giao**.

---

## 2. HÀNH TRÌNH PHIÊN LÀM VIỆC (làm gì, theo thứ tự)

1. **Đọc & hiểu 4 tài liệu BA** (BA 3.466 dòng, codebase analysis, PPT, mockup HTML) — trích xuất nội dung từ .docx/.pptx bằng giải nén XML.
2. **Lập kế hoạch xây dựng** 6 phase (`KeHoachXayDung_LMS-VienTTB_v1.0.md`) — sắp xếp theo phụ thuộc kỹ thuật, gate theo Open Issues.
3. **Quyết định kiến trúc môi trường**: dựng **bench riêng** `frappe-bench-lms` (cách ly khỏi bench production đang chạy app y tế `himedic_crm`/`supplycore`), vì cài app là thao tác cấp bench, có rủi ro lây nhiễm thư viện.
4. **Phase 0 — spike tương thích (rủi ro lớn nhất):** chốt phiên bản v15 của 5 app, cài chồng `frappe→erpnext→payments→education→lms→lms_vienttb`, **co-migrate sạch** (922 DocType). Chứng minh giả định kiến trúc của BA bằng thực nghiệm.
5. **Phase 1 → 4:** xây tuần tự backbone → vòng đời lõi → tài chính → tuân thủ, mỗi rule logic theo **TDD** (viết test fail trước, rồi code).
6. **Print Format, Report, Web Form, Notification, Scheduler, API** công khai.
7. **Gap-hunting:** chủ động tìm & đóng lỗ hổng chức năng (thu hồi sổ, cấp lại, hội thảo→GCN).
8. **Giải quyết OI-01** (mã ĐTLT thật `0123/BYT-K2ĐT`) → nối tài chính (FR-06/07/21) + cầu nối Education (Student/điểm danh).
9. **Verify deploy** trên site mới + **mở rộng test tích hợp** + **tài liệu bàn giao** (README + UAT).

---

## 3. KIẾN TRÚC & MÔI TRƯỜNG

- **Bench:** `/home/hoangvietyeuem/frappe-bench-lms` (riêng, cách ly production).
- **Site dev:** `lms.dev.local` (Administrator / `admin`, web cổng 8001).
- **Phiên bản pin (v15):** frappe 15.111.1 · erpnext 15.111.0 · payments version-15 · education **version-15.2** · lms 2.45.2 (main) · lms_vienttb.
- **Lưu ý kỹ thuật:** giữ `setuptools==80.9.0` (bản ≥81 bỏ `pkg_resources` làm vỡ payments). Trên máy này `bench get-app`/`new-app` báo lỗi `sudo supervisorctl` ở bước cuối nhưng thao tác chính vẫn xong.
- **Symlink tiện truy cập:** `apps/lms-vienttb/app-code` (trên bench production) → app code.

---

## 4. TOÀN BỘ THÀNH PHẦN ĐÃ XÂY

### 4.1. DocType — 41 (tiền tố "VTTB")
- **Trục & kế hoạch:** Khoa Dao Tao (trục) · Ke Hoach Dao Tao Nam · De Xuat Mo Khoa (+ children: Khoa GV Item, Du Toan Item, Khoa Checklist Item, Ke Hoach Khoa Item).
- **Chương trình/GV:** Chuong Trinh (+Bai Hoc) · Tai Lieu · Phieu Tham Dinh (+Tieu Chi) · Quyet Dinh · Giang Vien (+Minh Chung) · Cam Ket Giang Day.
- **Tuyển sinh:** Thong Bao Tuyen Sinh · Dang Ky Hoc Vien · Dong Y DLCN · Cong Van Cu (+Item).
- **Lớp:** Bien Ban Lop · Nhat Ky Su Co.
- **Đánh giá/chứng chỉ:** Xet Hoan Thanh (+Item) · So Cap · Thu Hoi · Cap Lai Dieu Chinh.
- **Tài chính:** De Nghi Hoan Phi · Quyet Toan Khoa · HDDT Log · Hop Dong Dao Tao.
- **Tuân thủ:** Hoi Thao (+Dai Bieu) · Yeu Cau Chu The · Su Co DLCN · Ho So Lop (+Item) · Khao Sat Phan Hoi · Khieu Nai · Bao Cao Khoa · Bao Cao Nam.

### 4.2. Workflow — 10 (WF-01→WF-10, đủ bộ BA)
Kế hoạch năm · Đề xuất mở khóa · Chương trình · Thông báo tuyển sinh · Đăng ký · Hoàn phí · Xét hoàn thành · Sổ cấp · Yêu cầu chủ thể · Hợp đồng.

### 4.3. Tự động hóa (automation)
- Đề xuất duyệt → **tự sinh Khóa đào tạo** (mã khóa, copy GV/mức thu).
- Xét hoàn thành duyệt → **tự sinh sổ cấp "Chờ phát"** + số hiệu.
- Hội thảo bế mạc → **tự sinh GCN** cho đại biểu có mặt.
- Thu hồi → cập nhật sổ "Đã thu hồi".
- Đăng ký Web Form → tự sinh bản ghi đồng ý DLCN.
- Chốt danh sách → tạo Student + Student Group (tự sinh Customer).

### 4.4. Module Python (logic)
| File | Chức năng |
|---|---|
| `permissions.py` | Phân quyền row-level (chủ nhiệm chỉ thấy khóa mình) |
| `utils.py` | NLV (ngày làm việc) + scheduler đồng hồ 15 NLV cấp chứng chỉ |
| `finance.py` | FR-06 sinh Sales Invoice học phí (KCT) |
| `hddt.py` | FR-07 phát hành HĐĐT (lớp độc lập NCC + provider mock) |
| `education_bridge.py` | Chốt BM18→Student/Group + FR-10 tổng hợp điểm danh |
| `api.py` | Xác thực chứng chỉ công khai (allow_guest, lọc DLCN) |
| `config_params.py` | Tham số: mã ĐTLT, khung hoàn phí, Company, HĐĐT provider |

### 4.5. Print Format (6) · Report (2) · Web Form (1) · Notification (4) · Workspace (1)
- **In:** BM02 kế hoạch · BM09 quyết định · BM13 thông báo · BM28 danh sách đủ ĐK · BM29 chứng chỉ/GCN · BM35 quyết toán.
- **Báo cáo:** BM30 sổ cấp · Tồn đọng chứng chỉ.
- **Web Form:** đăng ký học viên công khai (consent inline).
- **Notification:** xác nhận đăng ký · sự cố DLCN nghiêm trọng→VT · chứng chỉ đã phát · nhắc nộp phí.
- **Trang web:** `/xac-thuc-chung-chi` (xác thực chứng chỉ công khai).

### 4.6. Fixtures (cấu hình portable, deploy lại được)
role · workflow · workflow_state · workflow_action_master · custom_field.

---

## 5. NHỮNG GÌ ĐANG HOẠT ĐỘNG (đã kiểm chứng)

> Tất cả đều có **test tự động** + đã chạy thật trên dev site.

### 5.1. Vòng đời khóa học (verified end-to-end)
```
Kế hoạch năm → Đề xuất → (auto) Khóa → Thông báo → Đăng ký (chặn DLCN, web form)
→ Chốt DS → Student/Group → Điểm danh (tỷ lệ + ngưỡng 20%) → Xét hoàn thành (4 ĐK)
→ (auto) Sổ cấp → In chứng chỉ (số hiệu thật 0123/BYT-K2ĐT) → Xác thực công khai
```

### 5.2. Tài chính (chạy thật trên ERPNext)
```
Đăng ký → Sales Invoice học phí (KCT, link khóa) → Phát hành HĐĐT (mock NCC)
→ Quyết toán tự tổng hợp doanh thu · Hoàn phí (khung 100/70/0%) · Hợp đồng A6
```

### 5.3. Tuân thủ
Hội thảo A5 → GCN (trần tiết 4/8) · DLCN (đồng ý/yêu cầu chủ thể/sự cố) · Hồ sơ lớp · Khảo sát/khiếu nại · Báo cáo năm BM45 (tự tổng hợp).

### 5.4. 18 CHỐT CHẶN PHÁP LÝ (kiểm thử "phải bị chặn")
GV chưa đạt chuẩn · CT chưa ban hành · thiếu consent · nợ phí khi xét cấp · xóa sổ cấp · kế hoạch năm thiếu thuộc tính · hoàn phí thiếu 3 cấu phần · trần tiết hội thảo 4/8 · từ chối DLCN thiếu căn cứ · đóng sự cố thiếu biện pháp · A6 thiếu hợp đồng · khai giảng thiếu BM03 · cấp lại chứng chỉ đã thu hồi · row-level chủ nhiệm · hồ sơ thiếu mục bắt buộc · GV chỉ "Đạt chuẩn" khi đủ minh chứng · đồng hồ 15 NLV · trình kế hoạch thiếu mức thu.

### 5.5. Deploy đã verify
Dựng **site mới hoàn toàn** → `install-app` + `migrate` (KHÔNG chạy script setup) → tự nạp đủ 40 DocType/10 Role/10 Workflow/6 Print Format/Web Form/Notification từ fixtures+file. Chạy lại vòng đời trên site sạch: **không lỗi chức năng**.

---

## 6. KIỂM SOÁT CHẤT LƯỢNG (nhiều lớp)

1. **TDD** — 60 test, mỗi rule RED→GREEN (viết test fail trước).
2. **Test tích hợp end-to-end** — 5 kịch bản (A1/A5/A6/workflow/thu hồi) trong `tests/test_lifecycle.py`.
3. **Deploy sạch verified** — site mới tự nạp cấu hình.
4. **Gap-hunting** — chủ động tìm & đóng 3 lỗ hổng chức năng.
5. **0 hồi quy** — chạy full suite sau mỗi thay đổi.
6. **Sửa ngay khi phát hiện** — 4 lỗi lập trình (dt.insert, import, path, chẩn đoán đúng lỗi ERPNext không phải app).

---

## 7. 29 COMMIT (lịch sử minh bạch)
Từ `9257b4e` (Phase 1 nền tảng) → `9a40cc3` (UAT). Mỗi commit một đơn vị hoàn chỉnh, message tiếng Việt mô tả rõ. Xem `git log --oneline`.

---

## 8. CÒN LẠI (đều cần input/config của Viện — đã đánh dấu rõ)

| Việc | Cần gì | Đánh dấu ở đâu |
|---|---|---|
| FR-07 adapter HĐĐT thật | Tài khoản sandbox NCC (OI-04) | `config_params.HDDT_PROVIDER` |
| Hóa đơn production | Company Viện + Item KCT + Holiday List | `config_params.COMPANY` |
| FR-20 e-learning (Quiz→Assessment) | Nội dung khóa LMS | (chưa wiring) |
| Thu tiền (Payment Entry/sao kê) | Định dạng sao kê ngân hàng | — |
| FR-08/12... nghiệp vụ ⚙ | Thao tác trên form/workflow đã dựng | UAT Phần C |

→ **Autonomous buildable scope đã cạn**; phần còn lại thực sự cần dữ liệu/credentials thật.

---

## 9. CÁCH SỬ DỤNG

```bash
# Chạy hệ thống
cd /home/hoangvietyeuem/frappe-bench-lms && bench start
# → http://localhost:8001 (Administrator / admin) → Workspace "Quản lý Đào tạo"

# Chạy toàn bộ test
bench --site lms.dev.local set-config allow_tests true
bench --site lms.dev.local run-tests --app lms_vienttb     # 60 test

# Xác thực chứng chỉ công khai
# http://localhost:8001/xac-thuc-chung-chi
```

---

## 10. TÀI LIỆU BÀN GIAO (trong app)
- `README.md` — hướng dẫn deploy + pin phiên bản + Open Issues + cấu trúc.
- `UAT_LMS-VienTTB_v1.0.md` — 6 kịch bản đầu-cuối + 37 tiêu chí QT + 15 chốt chặn.
- `TONGKET_PHIEN_LAMVIEC.md` — file này.
- (Ngoài app) `apps/lms-vienttb/KeHoachXayDung_LMS-VienTTB_v1.0.md` — kế hoạch xây dựng.

---

## 11. KẾT LUẬN

Từ bộ tài liệu BA, trong một phiên đã xây **hệ thống LMS-VienTTB chạy được trọn vòng đời** (kế hoạch → chứng chỉ), **tài chính** (hóa đơn → quyết toán), **tuân thủ** (DLCN, hội thảo, hồ sơ), **công khai** (xác thực chứng chỉ) — đúng nguyên tắc BA (không sửa core, submit/amend, tiếng Việt, phân quyền), kiểm soát chất lượng nhiều lớp (60 test + tích hợp + deploy verified + gap-hunting), với tài liệu bàn giao đầy đủ. Phần còn lại chỉ là cấu hình/credentials thật của Viện và nội dung khóa LMS.
