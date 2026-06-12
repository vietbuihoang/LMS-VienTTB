# LMS VienTTB — Hệ thống quản lý hoạt động đào tạo

Hệ thống quản lý đào tạo của **Viện Trang thiết bị và Công trình y tế (NIMEC) — Bộ Y tế**, tin học hóa Bộ chính sách quản lý hoạt động đào tạo (37 quy trình QT01–37, 52 biểu mẫu BM01–52). Custom app tùy biến trên Frappe v15 + ERPNext + Education + LMS — **không sửa core**.

Căn cứ: Tài liệu BA `BA-LMSVTTB-2026-01 v1.0`. Kế hoạch xây dựng: `KeHoachXayDung_LMS-VienTTB_v1.0.md`.

## Kiến trúc

Một site Frappe, cài chồng theo thứ tự: `frappe → erpnext → payments → education → lms → lms_vienttb`.

| App | Nhánh pin (v15) |
|---|---|
| frappe | version-15 |
| erpnext | version-15 |
| payments | version-15 |
| education | version-15.2 |
| lms | main (v2.45.x) |
| **lms_vienttb** | (app này) |

> ⚠️ `setuptools==80.9.0` trong venv (setuptools ≥81 bỏ `pkg_resources`, làm vỡ payments/razorpay).

## Cài đặt (môi trường mới)

```bash
bench get-app lms_vienttb <repo-url>
bench --site <site> install-app erpnext payments education lms lms_vienttb
bench --site <site> migrate
```

`migrate` tự nạp toàn bộ cấu hình từ **fixtures + file chuẩn** (không cần chạy script `setup/build_*`):
- DocType (40), Workspace, Print Format (6), Web Form, Notification (3) — file trong app.
- Role (10), Workflow (10), Workflow State/Action, Custom Field — `lms_vienttb/fixtures/`.

> Các script `lms_vienttb/setup/build_*.py` là **công cụ tác giả** (đã sinh ra các file/fixtures trên); không cần chạy khi deploy.

## ⛔ Tham số phải cập nhật trước khi vận hành thật (Open Issues)

| OI | Việc | Ảnh hưởng |
|---|---|---|
| ~~OI-01~~ ✅ | Mã cơ sở ĐTLT = `0123/BYT-K2ĐT` (Viện cấp 12/6/2026) | Đã cập nhật `config_params.MA_DTLT`; số hiệu chứng chỉ dạng `[STT]/[Năm]/0123/BYT-K2ĐT-CC` |
| OI-03 | Mức thù lao/định mức chi | `config_params.HOAN_PHI` & quyết toán |
| OI-04 | NCC + sandbox HĐĐT | FR-07 (VTTB HDDT Log) |
| OI-05 | Phương án website | FR-19 công khai |
| OI-07/08 | Nhân sự DPO + thời hạn yêu cầu chủ thể | FR-16 |

## Chạy kiểm thử

```bash
bench --site <site> set-config allow_tests true
bench --site <site> run-tests --app lms_vienttb
```

43 test TDD, gồm test tích hợp end-to-end vòng đời (`lms_vienttb/tests/test_lifecycle.py`).

## 16 chốt chặn pháp lý (đã cài + test)

Chuẩn GV 24 tháng · chương trình "Đã ban hành" mới mở khóa · consent DLCN trước khi nhập · 4 điều kiện xét cấp · cấm xóa sổ cấp · phân quyền row-level chủ nhiệm · 3 thuộc tính kế hoạch năm · khung hoàn phí QT12 · 3 cấu phần khép hoàn phí · trần tiết hội thảo 4/8 · từ chối yêu cầu chủ thể phải nêu căn cứ · đóng sự cố phải có biện pháp · hồ sơ đủ mục mới nộp lưu · BM03 đủ trước khai giảng · khóa A6 phải có hợp đồng · đồng hồ 15 NLV cấp chứng chỉ.

## UAT (Phụ lục B — kịch bản đầu-cuối bắt buộc)

1. Khóa A1 trọn vòng đời: đề xuất → (auto) khóa → tuyển sinh → lớp → xét hoàn thành → (auto) sổ cấp → in chứng chỉ.
2. Khóa lưu động A7. 3. Trực tuyến kết hợp (QT37). 4. Hội thảo A5 cấp GCN. 5. Đặt hàng A6 theo hợp đồng.
6. Ngoại lệ: hoàn phí 3 mức · hủy lớp · thu hồi chứng chỉ · sự cố DLCN · yêu cầu chủ thể dữ liệu.

## Cấu trúc app

```
lms_vienttb/
├── lms_vienttb/doctype/        40 DocType VTTB (+ controller + test)
├── lms_vienttb/fixtures/       role, workflow, workflow_state, workflow_action_master, custom_field
├── lms_vienttb/print_format/   BM02, BM09, BM13, BM28, BM29, BM35
├── lms_vienttb/web_form/       dang-ky-hoc-vien (đăng ký công khai)
├── lms_vienttb/notification/   3 thông báo tự động
├── lms_vienttb/workspace/      "Quản lý Đào tạo"
├── lms_vienttb/permissions.py  row-level chủ nhiệm lớp
├── lms_vienttb/utils.py        NLV + scheduler đồng hồ thời hạn
├── lms_vienttb/config_params.py  tham số (mã ĐTLT, khung hoàn phí)
├── lms_vienttb/setup/          script tác giả build_* (tham khảo)
└── lms_vienttb/tests/          test tích hợp end-to-end
```

## License

MIT
