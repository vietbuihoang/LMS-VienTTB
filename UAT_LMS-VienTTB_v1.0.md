# KỊCH BẢN NGHIỆM THU (UAT) — HỆ THỐNG LMS-VienTTB

**Phiên bản:** 1.0 · **Căn cứ:** BA `BA-LMSVTTB-2026-01` Phụ lục B (tiêu chí hoàn thành 37 quy trình) + §12.2 (kịch bản đầu-cuối bắt buộc).
**Đối tượng thực hiện:** nghiệp vụ chủ trì từng phân hệ (QLKH, TTĐT, TCKT, HCTH, CM) + đầu mối CNTT.

---

## A. HƯỚNG DẪN CHUNG

### A.1. Chuẩn bị môi trường
1. Truy cập hệ thống TEST/UAT (`bench start` → http://<host>:8001), đăng nhập theo vai trò.
2. **Trước UAT thật phải cập nhật (nhóm B):**
   - Mã ĐTLT thật trong `config_params.MA_DTLT` (✅ đã = `0123/BYT-K2ĐT`).
   - Company của Viện (mã số thuế, tài khoản) + Item "Phí đào tạo" (KCT) + Holiday List → `config_params.COMPANY`.
   - Tài khoản sandbox HĐĐT → `config_params.HDDT_PROVIDER` (adapter NCC).
3. Nạp dữ liệu nền: chương trình/tài liệu đã ban hành, danh bạ giảng viên đạt chuẩn, danh mục đơn vị.

### A.2. Quy ước ghi nhận
- Mỗi tiêu chí: **Đạt / Không đạt / Có điều kiện** + ảnh chụp màn hình + ghi chú.
- Nghiệp vụ chủ trì **ký xác nhận** từng nhóm QT.
- Lỗi → ghi mã QT + bước + mô tả → đội CNTT xử lý → kiểm thử lại.

### A.3. Tài khoản vai trò UAT
| Vai trò | Role hệ thống | Dùng để test |
|---|---|---|
| Viện trưởng | VTTB Vien Truong | phê duyệt cuối các workflow |
| Lãnh đạo QLKH | VTTB QLKH Manager | thẩm định, sổ cấp, báo cáo |
| GĐ Trung tâm ĐT | VTTB TTDT Manager | mở khóa, tuyển sinh |
| Chủ nhiệm lớp | VTTB Chu Nhiem Lop | lớp, điểm danh (row-level) |
| Kế toán / KTT | VTTB TCKT Ke Toan / KTT | thu phí, hóa đơn, quyết toán |
| Văn thư | VTTB HCTH Van Thu | cấp số, đóng dấu, lưu trữ |
| Chuyên môn | VTTB CM Expert | thẩm định, duyệt đề thực hành |
| DPO | VTTB DPO | dữ liệu cá nhân |

---

## B. 6 KỊCH BẢN ĐẦU-CUỐI BẮT BUỘC (BA §12.2)

> Mỗi kịch bản chạy liền mạch; **dữ liệu phải chảy nối nhau không nhập lại**. Đã có test tự động tích hợp tương ứng (`lms_vienttb/tests/test_lifecycle.py`).

### KB1 — Khóa A1 trọn vòng đời (xương sống)
| # | Bước | Vai trò | Kết quả mong đợi |
|---|---|---|---|
| 1 | Lập Kế hoạch năm, thêm dòng khóa, trình duyệt | QLKH→VT | Chặn trình nếu dòng khóa thiếu đơn vị/mức thu/quý; duyệt ⇒ trạng thái "Đã phê duyệt" (WF-01) |
| 2 | Lập Đề xuất mở khóa (chọn chương trình đã ban hành, GV đạt chuẩn), duyệt | TTĐT→QLKH→TCKT→VT | Chặn nếu chương trình chưa ban hành / GV chưa đạt chuẩn. Duyệt (WF-02) ⇒ **tự sinh Khóa đào tạo** (mã khóa `[CT]-[YY]-[##]`) |
| 3 | Hoàn thiện BM03 (chủ nhiệm, GV, dự toán, lịch), khai giảng (submit khóa) | TTĐT | Chặn khai giảng nếu thiếu chủ nhiệm/GV/dự toán |
| 4 | Phát hành Thông báo tuyển sinh; đăng ký qua Web Form | TTĐT / công chúng | Web Form công khai; **chặn đăng ký nếu chưa tích đồng ý DLCN**; tự cấp mã HV; tự sinh bản ghi đồng ý |
| 5 | Xét điều kiện → "Đủ điều kiện"; chốt danh sách lớp | TTĐT | Tạo **Student + Student Group** (tự sinh Customer); link về khóa |
| 6 | Điểm danh từng buổi | Chủ nhiệm/GV | Tổng hợp tỷ lệ tham dự; vắng >20% ⇒ không đủ điều kiện dự kiểm tra |
| 7 | Xét hoàn thành (4 điều kiện), duyệt BM28 | Chủ nhiệm→QLKH→VT | **Chặn "Đủ điều kiện cấp" nếu thiếu 1/4 điều kiện**. Duyệt (WF-07) ⇒ **tự sinh sổ cấp "Chờ phát"** số hiệu `[STT]/[Năm]/0123/BYT-K2ĐT-CC` |
| 8 | In chứng chỉ; phát; công khai | QLKH/HCTH | Print Format BM29 đúng thể thức; **không xóa được sổ cấp** |
| 9 | Quyết toán khóa | TCKT | Tự tổng hợp doanh thu từ hóa đơn |
| 10 | Khép hồ sơ lớp | Chủ nhiệm/QLKH | Chặn khép nếu thiếu đầu mục bắt buộc |

### KB2 — Khóa lưu động A7
Như KB1 + checklist lưu động (thỏa thuận đơn vị đăng cai, giao nhận thiết bị). *Kết quả:* hồ sơ lưu động đầy đủ, thiết bị thu hồi.

### KB3 — Trực tuyến/kết hợp (QT37)
Như KB1 + LMS Batch + log tham dự online hợp nhất. *Trạng thái:* cầu nối LMS cần nội dung khóa (nhóm B).

### KB4 — Hội thảo A5 cấp GCN
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lập Hội thảo, thêm đại biểu (vai trò + số tiết) | **Chặn vượt trần tiết: tham dự ≤4, chủ trì/báo cáo ≤8** |
| 2 | Điểm danh vào-ra; bế mạc (submit) | **Tự sinh GCN (sổ cấp loại C3) chỉ cho đại biểu CÓ MẶT** (chặn người vắng) |
| 3 | In GCN | Print Format BM29 hiển thị "GIẤY CHỨNG NHẬN" |

### KB5 — Đặt hàng A6 theo hợp đồng
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lập hợp đồng (BM51), ký (WF-10) | Điều khoản chuẩn "≥80% + đạt KT, không cam kết tỷ lệ cấp" |
| 2 | Mở khóa A6, khai giảng | **Chặn khai giảng nếu chưa gắn hợp đồng** |

### KB6 — Nhóm ngoại lệ
| Tình huống | Kết quả mong đợi |
|---|---|
| Hoàn phí 3 mức | Trước khai giảng 100% · <30% thời lượng 70% · ≥30% 0% (tự tính); chặn khép thiếu 3 cấu phần |
| Thu hồi chứng chỉ | Sổ cấp ⇒ "Đã thu hồi"; **chặn cấp lại chứng chỉ đã thu hồi** |
| Sự cố DLCN nghiêm trọng | Notification VT+DPO; đồng hồ 24 giờ |
| Yêu cầu chủ thể dữ liệu | **Từ chối phải nêu căn cứ** (Điều 19 Luật 91/2025) |
| Xác thực chứng chỉ công khai | `/xac-thuc-chung-chi` trả 4 trường + hiệu lực; chứng chỉ thu hồi trả "Đã thu hồi" |

---

## C. TIÊU CHÍ NGHIỆM THU 37 QUY TRÌNH (Phụ lục B)

> Cột "Tự động" = đã có chốt chặn/automation/test trong hệ thống.

| QT | Tiêu chí hoàn thành (UAT phải chứng minh) | Thành phần | Tự động |
|---|---|---|---|
| QT01 | QĐ phê duyệt kế hoạch ký trước 31/12; công khai; 100% dòng khóa đủ 3 thuộc tính | VTTB Ke Hoach Nam + WF-01 | ✅ chặn trình thiếu 3 thuộc tính |
| QT02 | QĐ mở khóa đủ chữ ký thẩm định QLKH+TCKT; hồ sơ chuyển tuyển sinh | VTTB De Xuat + WF-02 | ✅ chặn CT chưa ban hành/GV chưa chuẩn; tự sinh khóa |
| QT03 | QĐ ban hành CT; biên bản thẩm định "đạt"; công khai | VTTB Chuong Trinh + WF-03 | ✅ |
| QT04 | Tài liệu có QĐ ban hành; khớp cấu trúc bài | VTTB Tai Lieu | ✅ |
| QT05 | 100% GV đứng lớp đạt chuẩn; đủ BM10/BM12 trước khai giảng | VTTB Giang Vien | ✅ chặn gán GV chưa đạt chuẩn |
| QT06 | Thông báo công khai + gửi đối tượng trước hạn ≥10 NLV | VTTB Thong Bao + WF-04 | ✅ |
| QT07 | 100% bản ghi đăng ký có đồng ý DLCN hợp lệ; chốt đúng hạn | Web Form + VTTB Dang Ky | ✅ chặn thiếu consent; tự cấp mã HV |
| QT08 | Danh sách đủ điều kiện ký; mọi người đăng ký có phản hồi | trạng thái xét trên Dang Ky | ⚙ thủ công |
| QT09 | Danh sách lớp ký trước khai giảng; khớp trạng thái phí | Student Group + bridge | ✅ tự tạo Student/Group |
| QT10 | 100% HV có trạng thái phí; số thu khớp; hóa đơn bàn giao trong ngày | Payment Entry + report BM20 | ⚙ cần cấu hình ngân hàng |
| QT11 | 100% khoản thu có hóa đơn đúng ngày; 0 sai sót quá 3 NLV | Sales Invoice + HĐĐT | ✅ phát hành (mock); ⛔ adapter thật OI-04 |
| QT12 | Chi hoàn trong 10 NLV; 3 cấu phần khớp; HV được phản hồi | VTTB De Nghi Hoan Phi + WF-06 | ✅ tự tính mức hoàn; chặn khép thiếu 3 cấu phần |
| QT13 | Khóa thực hiện ≥95% kế hoạch giờ; hồ sơ đủ BM36 | VTTB Khoa + Course Schedule | ⚙ thủ công |
| QT14 | Như QT13; thiết bị thu hồi; xác nhận đơn vị đăng cai | checklist lưu động | ⚙ thủ công |
| QT15 | 100% buổi có điểm danh xác nhận; tổng hợp khớp | Student Attendance + tong_hop_diem_danh | ✅ tỷ lệ + ngưỡng 20% |
| QT16 | 100% HV dự kiểm tra có kết quả; phúc khảo xong trước BM28 | VTTB De Kiem Tra + Assessment | ⚙ thủ công |
| QT17 | BM28 được duyệt; mọi HV có kết luận; thông báo người không đạt | VTTB Xet Hoan Thanh + WF-07 | ✅ chặn "đủ điều kiện" thiếu 4 ĐK |
| QT18 | 100% người trong BM28 nhận đúng loại văn bản trong 15 NLV; BM30 khớp công khai | VTTB So Cap + Print BM29 | ✅ tự sinh sổ cấp; đồng hồ 15 NLV |
| QT19 | Sổ khóa năm đúng hạn; 0 chênh lệch; xác minh trả lời 5 NLV | VTTB So Cap (cấm xóa) + Report BM30 | ✅ cấm xóa; API xác thực |
| QT20 | Xử lý cấp lại/thu hồi đúng hạn; BM30 đủ vết; thông báo các bên | VTTB Thu Hoi / Cap Lai Dieu Chinh | ✅ thu hồi cập nhật sổ; chặn cấp lại chứng chỉ thu hồi |
| QT21 | Kết quả khảo sát trong BM34; danh mục cải tiến có đầu mối + hạn | VTTB Khao Sat / Bao Cao Khoa | ⚙ thủ công |
| QT22 | 100% vụ khiếu nại trả lời văn bản đúng hạn, có hồ sơ | VTTB Khieu Nai | ⚙ thủ công |
| QT23 | BM38 kết luận "Đạt"; BM37 ký 2 bên; hồ sơ tra cứu theo mã | VTTB Ho So Lop | ✅ chặn khép thiếu mục bắt buộc |
| QT24 | 100% hồ sơ nộp lưu đúng đợt; hủy đúng thủ tục; sao lưu kép | VTTB Ho So Lop + retention | ⚙ thủ công + scheduler |
| QT25 | Đủ nền tảng BM40/41/49 + DPIA; 100% yêu cầu chủ thể có BM43 đúng hạn | VTTB Dong Y / Yeu Cau Chu The + WF-09 | ✅ chặn từ chối thiếu căn cứ |
| QT26 | 100% lần cung cấp dữ liệu có hồ sơ 5 thành phần | VTTB Cung Cap Du Lieu | ⚙ thủ công |
| QT27 | 100% nghĩa vụ báo cáo đúng hạn, có bằng chứng gửi | VTTB Bao Cao Nam (BM45) | ✅ tự tổng hợp; scheduler nhắc |
| QT28 | BM46 được VT duyệt; ≥90% phát hiện đóng đúng hạn | VTTB Kiem Tra Noi Bo | ⚙ thủ công |
| QT29 | 4 đợt rà soát quý có BM47; mức khẩn 3 NLV | VTTB Van Ban PL | ⚙ scheduler nhắc |
| QT30 | ≥95% điểm bàn giao đúng hạn; tồn đọng xử lý giao ban | 7 điểm bàn giao | ⚙ thủ công |
| QT31 | Hợp đồng thanh lý; công nợ 0/có lộ trình; BM35 hoàn tất | VTTB Hop Dong + WF-10 | ✅ chặn A6 thiếu hợp đồng |
| QT32 | GCN phát trong 10 NLV; 0 chênh lệch cấp–điểm danh; hồ sơ đủ 7 thành phần | VTTB Hoi Thao | ✅ trần tiết 4/8; GCN chỉ người có mặt |
| QT33 | BM35 ký trong 15 NLV; 0 chi ngoài dự toán; hoàn ứng đủ | VTTB Quyet Toan Khoa | ✅ tự tổng hợp doanh thu |
| QT34 | Rà soát quý không thiếu/lệch nghĩa vụ công khai | publish + bằng chứng | ⚙ thủ công |
| QT35 | Sự cố đóng đúng kịch bản–hạn; nghiêm trọng báo VT | VTTB Nhat Ky Su Co | ✅ chặn đóng thiếu biện pháp |
| QT36 | Hồ sơ năng lực đầy đủ; 100% khóa KTYK có thông báo trước | hồ sơ ĐTLT | ⚙ thủ công |
| QT37 | 100% buổi online có log; minh chứng hợp nhất vào hồ sơ | LMS bridge | ⚙ cần nội dung LMS |

**Tổng kết:** 18 tiêu chí có **chốt chặn/automation + test tự động** (✅); phần còn lại (⚙) là thao tác nghiệp vụ trên form/workflow đã dựng — UAT xác nhận luồng + phân quyền.

---

## D. CHECKLIST CHỐT CHẶN PHÁP LÝ (kiểm thử tiêu cực — "phải bị chặn")

| # | Thử thao tác SAI | Hệ thống phải chặn |
|---|---|---|
| 1 | Gán giảng viên trạng thái "Chờ duyệt" vào khóa | ✅ chặn |
| 2 | Mở khóa với chương trình chưa "Đã ban hành" | ✅ chặn |
| 3 | Đăng ký học viên không tích đồng ý DLCN | ✅ chặn |
| 4 | Kết luận "Đủ điều kiện cấp" khi học viên nợ phí | ✅ chặn |
| 5 | Xóa một bản ghi sổ cấp | ✅ chặn (lưu vĩnh viễn) |
| 6 | Trình duyệt kế hoạch năm thiếu mức thu dòng khóa | ✅ chặn |
| 7 | Khép hồ sơ hoàn phí thiếu cấu phần Hóa đơn | ✅ chặn |
| 8 | Đại biểu hội thảo "Tham dự" ghi 5 tiết | ✅ chặn (trần 4) |
| 9 | Từ chối yêu cầu chủ thể dữ liệu không nêu căn cứ | ✅ chặn |
| 10 | Đóng sự cố chưa ghi biện pháp xử lý | ✅ chặn |
| 11 | Khai giảng khóa A6 chưa có hợp đồng | ✅ chặn |
| 12 | Khai giảng khóa chưa có dự toán/chủ nhiệm | ✅ chặn |
| 13 | Cấp lại chứng chỉ đã thu hồi | ✅ chặn |
| 14 | Chủ nhiệm lớp A xem khóa của chủ nhiệm B | ✅ chặn (row-level) |
| 15 | Khép hồ sơ lớp thiếu đầu mục bắt buộc | ✅ chặn |

---

## E. KIỂM CHỨNG TỰ ĐỘNG (regression)

```bash
bench --site <site> set-config allow_tests true
bench --site <site> run-tests --app lms_vienttb
```
→ **60 test** (5 tích hợp end-to-end) phải xanh trước mỗi đợt UAT/triển khai.

## F. ĐIỀU KIỆN QUA UAT
1. 6 kịch bản đầu-cuối (Phần B) Đạt, nghiệp vụ ký.
2. 37 tiêu chí QT (Phần C) Đạt hoặc Có điều kiện (ghi rõ điều kiện).
3. 15 chốt chặn (Phần D) đều chặn đúng.
4. Bộ test tự động xanh.
5. **Đã cấu hình nhóm B** (HĐĐT thật, Company Viện) trước khi cấp chứng chỉ/hóa đơn THẬT.
6. Chạy song song ≥1 khóa thật trước cắt chuyển.
