# Copyright (c) 2026, NIMEC and contributors
# Phase 1c: trục VTTB Khoa Dao Tao + children, và VTTB De Xuat Mo Khoa (tối thiểu, gỡ phụ thuộc Link).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase1c.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms

LOAI_HINH = "A1 - ĐTLT cán bộ y tế\nA2 - Bồi dưỡng/cập nhật\nA3 - Tập huấn ngắn hạn\nA4 - Đào tạo kiểm định viên\nA5 - Hội thảo/tọa đàm\nA6 - Đào tạo đặt hàng\nA7 - Đào tạo lưu động\nA8 - Phối hợp/liên kết"


def _build_children():
    # BM10 — giảng viên theo khóa (dùng chung cho đề xuất & khóa)
    _make_doctype({
        "name": "VTTB Khoa GV Item",
        "istable": 1, "editable_grid": 1,
        "fields": [
            {"fieldname": "giang_vien", "label": "Giảng viên", "fieldtype": "Link",
             "options": "VTTB Giang Vien", "reqd": 1, "in_list_view": 1, "columns": 3},
            {"fieldname": "bai_giang", "label": "Bài giảng", "fieldtype": "Data",
             "in_list_view": 1, "columns": 3},
            {"fieldname": "tiet_lt", "label": "Tiết LT", "fieldtype": "Int", "in_list_view": 1, "columns": 1},
            {"fieldname": "tiet_th", "label": "Tiết TH", "fieldtype": "Int", "in_list_view": 1, "columns": 1},
            {"fieldname": "vai_tro", "label": "Vai trò", "fieldtype": "Select",
             "options": "GV chính\nTrợ giảng\nDự phòng", "in_list_view": 1, "columns": 2},
            {"fieldname": "minh_chung", "label": "Minh chứng", "fieldtype": "Small Text"},
        ],
        "permissions": [],
    })
    # Dự toán khoản mục (7 khoản chuẩn)
    _make_doctype({
        "name": "VTTB Du Toan Item",
        "istable": 1, "editable_grid": 1,
        "fields": [
            {"fieldname": "khoan_muc", "label": "Khoản mục", "fieldtype": "Select", "reqd": 1,
             "in_list_view": 1, "columns": 4,
             "options": ("Thù lao GV/trợ giảng\nIn tài liệu – VPP\nVật tư – thiết bị TH\n"
                         "Thuê hội trường/chi lưu động\nChi quản lý – khánh tiết\nChi khác\nDự phòng")},
            {"fieldname": "du_toan", "label": "Dự toán", "fieldtype": "Currency", "in_list_view": 1, "columns": 3},
            {"fieldname": "ghi_chu", "label": "Ghi chú", "fieldtype": "Small Text"},
        ],
        "permissions": [],
    })
    # Checklist chuẩn bị / lưu động / KTYK
    _make_doctype({
        "name": "VTTB Khoa Checklist Item",
        "istable": 1, "editable_grid": 1,
        "fields": [
            {"fieldname": "hang_muc", "label": "Hạng mục", "fieldtype": "Data", "reqd": 1,
             "in_list_view": 1, "columns": 5},
            {"fieldname": "bat_buoc", "label": "Bắt buộc", "fieldtype": "Check", "in_list_view": 1, "columns": 1},
            {"fieldname": "da_hoan_thanh", "label": "Đã hoàn thành", "fieldtype": "Check",
             "in_list_view": 1, "columns": 1},
            {"fieldname": "ngay", "label": "Ngày", "fieldtype": "Date", "in_list_view": 1, "columns": 2},
            {"fieldname": "nguoi_xac_nhan", "label": "Người xác nhận", "fieldtype": "Link", "options": "User"},
        ],
        "permissions": [],
    })


def _build_de_xuat():
    # BM01 + BM04 (FR-02) — bản tối thiểu để trục tham chiếu; WF-02 + automation bổ sung Phase 2
    _make_doctype({
        "name": "VTTB De Xuat Mo Khoa",
        "naming_rule": "Expression", "autoname": "format:PDX-{YY}-{#####}",
        "title_field": "ten_khoa",
        "track_changes": 1, "is_submittable": 1,
        "fields": [
            {"fieldname": "che_do", "label": "Chế độ đề xuất", "fieldtype": "Select", "reqd": 1,
             "in_list_view": 1,
             "options": "Kế hoạch năm\nMở khóa cụ thể\nBổ sung ngoài kế hoạch"},
            {"fieldname": "ten_khoa", "label": "Tên khóa", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
            {"fieldname": "loai_hinh", "label": "Loại hình", "fieldtype": "Select",
             "options": LOAI_HINH, "reqd": 1, "in_list_view": 1},
            {"fieldname": "col1", "fieldtype": "Column Break"},
            {"fieldname": "chuong_trinh", "label": "Chương trình áp dụng", "fieldtype": "Link",
             "options": "VTTB Chuong Trinh", "reqd": 1,
             "description": "Chặn nếu chưa ở trạng thái Đã ban hành (validate Phase 2)"},
            {"fieldname": "loai_van_ban_xn", "label": "Loại văn bản xác nhận", "fieldtype": "Select",
             "options": "C1\nC2\nC3\nC4"},
            {"fieldname": "sec1", "label": "Quy mô & nhu cầu", "fieldtype": "Section Break"},
            {"fieldname": "can_cu_nhu_cau", "label": "Căn cứ nhu cầu", "fieldtype": "Small Text", "reqd": 1},
            {"fieldname": "doi_tuong_dieu_kien", "label": "Đối tượng + điều kiện đầu vào",
             "fieldtype": "Small Text", "reqd": 1},
            {"fieldname": "so_luong", "label": "Số lượng dự kiến", "fieldtype": "Int", "reqd": 1},
            {"fieldname": "so_lop", "label": "Số lớp", "fieldtype": "Int"},
            {"fieldname": "so_tiet", "label": "Tổng tiết", "fieldtype": "Int"},
            {"fieldname": "col2", "fieldtype": "Column Break"},
            {"fieldname": "tu_ngay", "label": "Từ ngày", "fieldtype": "Date"},
            {"fieldname": "den_ngay", "label": "Đến ngày", "fieldtype": "Date"},
            {"fieldname": "hinh_thuc", "label": "Hình thức", "fieldtype": "Select",
             "options": "Tại Viện\nLưu động\nTrực tuyến\nKết hợp"},
            {"fieldname": "dia_diem", "label": "Địa điểm", "fieldtype": "Data"},
            {"fieldname": "muc_thu_de_xuat", "label": "Mức thu đề xuất", "fieldtype": "Currency"},
            {"fieldname": "du_toan_so_bo", "label": "Dự toán sơ bộ", "fieldtype": "Attach"},
            {"fieldname": "sec2", "label": "Giảng viên dự kiến", "fieldtype": "Section Break"},
            {"fieldname": "giang_vien_du_kien", "label": "Giảng viên dự kiến (từ danh bạ đạt chuẩn)",
             "fieldtype": "Table", "options": "VTTB Khoa GV Item"},
            {"fieldname": "sec3", "label": "Thẩm định", "fieldtype": "Section Break"},
            {"fieldname": "y_kien_qlkh", "label": "Ý kiến QLKH", "fieldtype": "Small Text"},
            {"fieldname": "y_kien_tckt", "label": "Ý kiến TCKT (giá)", "fieldtype": "Small Text"},
            {"fieldname": "ly_do_tu_choi", "label": "Lý do từ chối", "fieldtype": "Small Text"},
        ],
        "permissions": _std_perms(["VTTB TTDT Manager", "VTTB QLKH Manager", "VTTB TCKT Ke Toan",
                                   "VTTB Vien Truong"]),
    })


def _build_truc():
    # BM03 — VTTB Khoa Dao Tao: thực thể TRỤC (§7.3.1)
    _make_doctype({
        "name": "VTTB Khoa Dao Tao",
        "naming_rule": "By fieldname", "autoname": "field:ma_khoa",
        "title_field": "ten_khoa",
        "track_changes": 1, "track_views": 1, "is_submittable": 1,
        "fields": [
            {"fieldname": "sec_cb", "label": "Thông tin khóa", "fieldtype": "Section Break"},
            {"fieldname": "ma_khoa", "label": "Mã khóa", "fieldtype": "Data", "reqd": 1, "unique": 1,
             "in_list_view": 1, "description": "[mã CT]-[YY]-[##], vd QLTBYT48-26-01"},
            {"fieldname": "ten_khoa", "label": "Tên khóa đào tạo", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
            {"fieldname": "de_xuat", "label": "Đề xuất mở khóa", "fieldtype": "Link",
             "options": "VTTB De Xuat Mo Khoa", "description": "Nguồn sinh ra khóa (FR-02)"},
            {"fieldname": "chuong_trinh", "label": "Chương trình áp dụng", "fieldtype": "Link",
             "options": "VTTB Chuong Trinh", "reqd": 1, "in_list_view": 1,
             "description": "Validate trạng thái Đã ban hành (Phase 2)"},
            {"fieldname": "col_cb", "fieldtype": "Column Break"},
            {"fieldname": "loai_hinh", "label": "Loại hình", "fieldtype": "Select",
             "options": LOAI_HINH, "reqd": 1, "in_list_view": 1},
            {"fieldname": "loai_hinh_phu", "label": "Loại hình phụ (loại kép)", "fieldtype": "Select",
             "options": "\n" + LOAI_HINH},
            {"fieldname": "hinh_thuc", "label": "Hình thức tổ chức", "fieldtype": "Select",
             "options": "Tại Viện\nLưu động\nTrực tuyến\nKết hợp", "reqd": 1},
            {"fieldname": "loai_van_ban_xn", "label": "Loại văn bản xác nhận", "fieldtype": "Select",
             "options": "C1\nC2\nC3\nC4\nC5"},

            {"fieldname": "sec_tg", "label": "Thời gian – quy mô – mức thu", "fieldtype": "Section Break"},
            {"fieldname": "tu_ngay", "label": "Từ ngày", "fieldtype": "Date", "reqd": 1},
            {"fieldname": "den_ngay", "label": "Đến ngày", "fieldtype": "Date", "reqd": 1},
            {"fieldname": "dia_diem", "label": "Địa điểm", "fieldtype": "Data", "reqd": 1},
            {"fieldname": "col_tg", "fieldtype": "Column Break"},
            {"fieldname": "so_hv_toi_thieu", "label": "Số HV tối thiểu", "fieldtype": "Int", "reqd": 1, "default": 20},
            {"fieldname": "so_hv_toi_da", "label": "Số HV tối đa", "fieldtype": "Int", "reqd": 1, "default": 40},
            {"fieldname": "muc_thu", "label": "Mức thu (đồng/HV)", "fieldtype": "Currency", "reqd": 1,
             "description": "Từ phương án giá đã duyệt — nguồn duy nhất cho BM13, hóa đơn"},

            {"fieldname": "sec_lop", "label": "Lớp & nền tảng", "fieldtype": "Section Break"},
            {"fieldname": "chu_nhiem_lop", "label": "Chủ nhiệm lớp", "fieldtype": "Link", "options": "User",
             "reqd": 1, "description": "Căn cứ phân quyền row-level"},
            {"fieldname": "student_group", "label": "Lớp (Student Group)", "fieldtype": "Link",
             "options": "Student Group", "description": "Sinh tự động khi chốt BM18"},
            {"fieldname": "lms_batch", "label": "LMS Batch", "fieldtype": "Link", "options": "LMS Batch",
             "description": "Với khóa trực tuyến/kết hợp"},
            {"fieldname": "col_lop", "fieldtype": "Column Break"},
            {"fieldname": "trang_thai_van_hanh", "label": "Trạng thái", "fieldtype": "Select", "reqd": 1,
             "in_list_view": 1, "default": "Chuẩn bị",
             "options": "Chuẩn bị\nTuyển sinh\nĐang học\nKết thúc\nQuyết toán xong\nĐã khép hồ sơ"},

            {"fieldname": "sec_gv", "label": "Giảng viên (BM10)", "fieldtype": "Section Break"},
            {"fieldname": "giang_vien", "label": "Danh sách giảng viên", "fieldtype": "Table",
             "options": "VTTB Khoa GV Item", "reqd": 1},
            {"fieldname": "sec_dt", "label": "Dự toán chi tiết", "fieldtype": "Section Break"},
            {"fieldname": "du_toan", "label": "Dự toán theo khoản mục", "fieldtype": "Table",
             "options": "VTTB Du Toan Item", "reqd": 1},
            {"fieldname": "sec_cl", "label": "Chuẩn bị & dự phòng", "fieldtype": "Section Break"},
            {"fieldname": "checklist_chuan_bi", "label": "Checklist chuẩn bị/lưu động/KTYK",
             "fieldtype": "Table", "options": "VTTB Khoa Checklist Item"},
            {"fieldname": "phuong_an_du_phong", "label": "Phương án dự phòng sự cố", "fieldtype": "Small Text"},
        ],
        "permissions": _std_perms(["VTTB TTDT Manager", "VTTB Chu Nhiem Lop", "VTTB QLKH Manager",
                                   "VTTB Vien Truong"]),
    })


def run():
    _build_children()
    _build_de_xuat()
    _build_truc()
    frappe.db.commit()
    for dt in ["VTTB Khoa GV Item", "VTTB Du Toan Item", "VTTB Khoa Checklist Item",
               "VTTB De Xuat Mo Khoa", "VTTB Khoa Dao Tao"]:
        print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
