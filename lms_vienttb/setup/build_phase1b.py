# Copyright (c) 2026, NIMEC and contributors
# Phase 1b: cụm Chương trình – Tài liệu – Thẩm định – Quyết định (FR-03, BM05–BM09).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase1b.run
# Thứ tự tạo tôn trọng phụ thuộc Link: Quyet Dinh -> Chuong Trinh(+Bai Hoc) -> Tai Lieu -> Phieu Tham Dinh.

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms


def _build_quyet_dinh():
    # BM09 — dùng chung cho QĐ ban hành CT/TL, mở lớp, thu hồi
    _make_doctype({
        "name": "VTTB Quyet Dinh",
        "naming_rule": "Expression",
        "autoname": "format:QD-{loai_qd_ma}-{#####}",
        "title_field": "trich_yeu",
        "track_changes": 1,
        "is_submittable": 1,
        "fields": [
            {"fieldname": "loai_qd", "label": "Loại quyết định", "fieldtype": "Select", "reqd": 1,
             "in_list_view": 1,
             "options": "Ban hành chương trình-tài liệu\nMở lớp\nThu hồi chứng chỉ\nKhác"},
            {"fieldname": "loai_qd_ma", "label": "Mã loại", "fieldtype": "Data", "default": "CT",
             "hidden": 1, "description": "Phục vụ autoname"},
            {"fieldname": "so_van_ban", "label": "Số văn bản", "fieldtype": "Data", "in_list_view": 1,
             "description": "[số]/QĐ-VTTBCTYT — HCTH cấp"},
            {"fieldname": "ngay_ky", "label": "Ngày ký", "fieldtype": "Date", "in_list_view": 1},
            {"fieldname": "col1", "fieldtype": "Column Break"},
            {"fieldname": "nguoi_ky", "label": "Người ký", "fieldtype": "Link", "options": "User", "reqd": 1},
            {"fieldname": "file_uy_quyen", "label": "Văn bản ủy quyền (nếu có)", "fieldtype": "Attach"},
            {"fieldname": "sec1", "label": "Nội dung", "fieldtype": "Section Break"},
            {"fieldname": "trich_yeu", "label": "Trích yếu", "fieldtype": "Data", "reqd": 1},
            {"fieldname": "can_cu", "label": "Phần căn cứ", "fieldtype": "Text Editor",
             "description": "Mẫu sẵn theo BM09 (thể thức NĐ 30/2020)"},
            {"fieldname": "doi_tuong_type", "label": "Loại đối tượng kèm theo", "fieldtype": "Link",
             "options": "DocType"},
            {"fieldname": "doi_tuong", "label": "Đối tượng kèm theo", "fieldtype": "Dynamic Link",
             "options": "doi_tuong_type"},
            {"fieldname": "file_ban_chinh", "label": "Bản scan có dấu", "fieldtype": "Attach"},
        ],
        "permissions": _std_perms(["VTTB QLKH Manager", "VTTB HCTH Van Thu", "VTTB Vien Truong"]),
    })


def _build_chuong_trinh():
    # Child BM06: Bài học
    _make_doctype({
        "name": "VTTB Bai Hoc",
        "istable": 1, "editable_grid": 1,
        "fields": [
            {"fieldname": "stt", "label": "STT", "fieldtype": "Int", "in_list_view": 1, "columns": 1},
            {"fieldname": "ten_bai", "label": "Tên bài", "fieldtype": "Data", "reqd": 1,
             "in_list_view": 1, "columns": 3},
            {"fieldname": "muc_tieu_bai", "label": "Mục tiêu bài", "fieldtype": "Small Text"},
            {"fieldname": "tong_tiet", "label": "Tổng tiết", "fieldtype": "Int", "in_list_view": 1, "columns": 1},
            {"fieldname": "tiet_lt", "label": "LT", "fieldtype": "Int", "in_list_view": 1, "columns": 1},
            {"fieldname": "tiet_th", "label": "TH", "fieldtype": "Int", "in_list_view": 1, "columns": 1},
            {"fieldname": "noi_dung_chinh", "label": "Nội dung chính", "fieldtype": "Small Text"},
            {"fieldname": "hoat_dong", "label": "Hoạt động dạy-học", "fieldtype": "Small Text"},
            {"fieldname": "hoc_lieu", "label": "Học liệu – thiết bị", "fieldtype": "Small Text"},
            {"fieldname": "luong_gia", "label": "Phương pháp lượng giá", "fieldtype": "Small Text"},
        ],
        "permissions": [],
    })
    # BM05 — Khung chương trình
    _make_doctype({
        "name": "VTTB Chuong Trinh",
        "naming_rule": "By fieldname", "autoname": "field:ma_chuong_trinh",
        "title_field": "ten_chuong_trinh",
        "track_changes": 1, "is_submittable": 1,
        "fields": [
            {"fieldname": "ma_chuong_trinh", "label": "Mã chương trình", "fieldtype": "Data",
             "reqd": 1, "unique": 1, "in_list_view": 1, "description": "vd QLTBYT-48, RO-30"},
            {"fieldname": "ten_chuong_trinh", "label": "Tên chương trình", "fieldtype": "Data",
             "reqd": 1, "in_list_view": 1},
            {"fieldname": "loai", "label": "Loại chương trình", "fieldtype": "Select", "reqd": 1,
             "in_list_view": 1,
             "options": "ĐTLT\nCập nhật KTYK\nĐào tạo thường xuyên GDNN"},
            {"fieldname": "col1", "fieldtype": "Column Break"},
            {"fieldname": "tong_so_tiet", "label": "Tổng tiết", "fieldtype": "Int", "reqd": 1},
            {"fieldname": "tiet_lt", "label": "Tiết LT", "fieldtype": "Int"},
            {"fieldname": "tiet_th", "label": "Tiết TH", "fieldtype": "Int"},
            {"fieldname": "sec_nd", "label": "Nội dung (BM05)", "fieldtype": "Section Break"},
            {"fieldname": "gioi_thieu", "label": "Giới thiệu + căn cứ", "fieldtype": "Text Editor"},
            {"fieldname": "muc_tieu", "label": "Mục tiêu (KAS)", "fieldtype": "Text Editor",
             "description": "Kiến thức – kỹ năng – thái độ"},
            {"fieldname": "doi_tuong", "label": "Đối tượng – yêu cầu đầu vào", "fieldtype": "Small Text",
             "description": "Căn cứ xét QT08"},
            {"fieldname": "phuong_phap", "label": "Phương pháp dạy-học", "fieldtype": "Text Editor"},
            {"fieldname": "tieu_chuan_gv", "label": "Tiêu chuẩn GV – trợ giảng", "fieldtype": "Text Editor"},
            {"fieldname": "thiet_bi", "label": "Thiết bị – học liệu", "fieldtype": "Text Editor"},
            {"fieldname": "to_chuc", "label": "Hướng dẫn tổ chức", "fieldtype": "Text Editor"},
            {"fieldname": "danh_gia", "label": "Đánh giá + điều kiện cấp", "fieldtype": "Text Editor"},
            {"fieldname": "sec_bh", "label": "Chương trình chi tiết (BM06)", "fieldtype": "Section Break"},
            {"fieldname": "bai_hoc", "label": "Bài học", "fieldtype": "Table", "options": "VTTB Bai Hoc", "reqd": 1},
            {"fieldname": "sec_bh2", "label": "Trực tuyến & ban hành", "fieldtype": "Section Break"},
            {"fieldname": "cho_phep_truc_tuyen", "label": "Cho phép trực tuyến", "fieldtype": "Check"},
            {"fieldname": "pham_vi_online", "label": "Phạm vi nội dung dạy online", "fieldtype": "Small Text",
             "depends_on": "eval:doc.cho_phep_truc_tuyen"},
            {"fieldname": "nguon_ngoai", "label": "Dùng chương trình cơ sở khác", "fieldtype": "Check"},
            {"fieldname": "file_dong_y_ngoai", "label": "Văn bản đồng ý của cơ sở", "fieldtype": "Attach",
             "depends_on": "eval:doc.nguon_ngoai", "mandatory_depends_on": "eval:doc.nguon_ngoai"},
            {"fieldname": "col2", "fieldtype": "Column Break"},
            {"fieldname": "quyet_dinh_ban_hanh", "label": "QĐ ban hành", "fieldtype": "Link",
             "options": "VTTB Quyet Dinh", "description": "Điều kiện để dùng cho mở khóa"},
            {"fieldname": "phien_ban", "label": "Phiên bản", "fieldtype": "Data", "default": "1.0"},
            {"fieldname": "ngay_ra_soat_ke_tiep", "label": "Hạn rà soát kế tiếp", "fieldtype": "Date",
             "description": "≤ 2 năm hoặc khi VBPL chuyên ngành đổi"},
        ],
        "permissions": _std_perms(["VTTB QLKH Manager", "VTTB CM Expert", "VTTB Vien Truong"]),
    })


def _build_tai_lieu():
    _make_doctype({
        "name": "VTTB Tai Lieu",
        "naming_rule": "Expression (old style)", "autoname": "TL-.#####",
        "title_field": "ten_tai_lieu",
        "track_changes": 1, "is_submittable": 1,
        "fields": [
            {"fieldname": "ten_tai_lieu", "label": "Tên tài liệu", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
            {"fieldname": "chuong_trinh", "label": "Dùng cho chương trình", "fieldtype": "Link",
             "options": "VTTB Chuong Trinh", "reqd": 1, "in_list_view": 1},
            {"fieldname": "phien_ban", "label": "Phiên bản", "fieldtype": "Data", "reqd": 1, "default": "1.0"},
            {"fieldname": "col1", "fieldtype": "Column Break"},
            {"fieldname": "nguon", "label": "Nguồn", "fieldtype": "Select", "reqd": 1,
             "options": "Tự biên soạn\nSử dụng lại (kèm văn bản đồng ý)"},
            {"fieldname": "quyet_dinh_ban_hanh", "label": "Số QĐ + ngày ban hành", "fieldtype": "Link",
             "options": "VTTB Quyet Dinh", "reqd": 1},
            {"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select", "reqd": 1,
             "in_list_view": 1, "options": "Dự thảo\nĐã ban hành\nHết lưu hành", "default": "Dự thảo"},
            {"fieldname": "sec1", "label": "Tệp", "fieldtype": "Section Break"},
            {"fieldname": "file_chuan", "label": "File chuẩn", "fieldtype": "Attach", "reqd": 1},
            {"fieldname": "bo_cau_hoi", "label": "Bộ câu hỏi kiểm tra (hạn chế)", "fieldtype": "Attach"},
        ],
        "permissions": _std_perms(["VTTB QLKH Manager", "VTTB CM Expert"]),
    })


def _build_phieu_tham_dinh():
    # Child: 8 tiêu chí BM08
    _make_doctype({
        "name": "VTTB Tham Dinh Tieu Chi",
        "istable": 1, "editable_grid": 1,
        "fields": [
            {"fieldname": "tieu_chi", "label": "Tiêu chí", "fieldtype": "Data", "reqd": 1,
             "in_list_view": 1, "columns": 6},
            {"fieldname": "ket_qua", "label": "Kết quả", "fieldtype": "Select",
             "options": "Đạt\nĐạt có chỉnh sửa\nKhông đạt", "in_list_view": 1, "columns": 3},
            {"fieldname": "y_kien_tc", "label": "Ý kiến", "fieldtype": "Small Text"},
        ],
        "permissions": [],
    })
    _make_doctype({
        "name": "VTTB Phieu Tham Dinh",
        "naming_rule": "Expression (old style)", "autoname": "PTD-.#####",
        "track_changes": 1, "is_submittable": 1,
        "fields": [
            {"fieldname": "doi_tuong_type", "label": "Loại đối tượng thẩm định", "fieldtype": "Select",
             "options": "VTTB Chuong Trinh\nVTTB Tai Lieu", "reqd": 1, "in_list_view": 1},
            {"fieldname": "doi_tuong", "label": "Đối tượng thẩm định", "fieldtype": "Dynamic Link",
             "options": "doi_tuong_type", "reqd": 1, "in_list_view": 1},
            {"fieldname": "col1", "fieldtype": "Column Break"},
            {"fieldname": "thanh_vien", "label": "Thành viên hội đồng", "fieldtype": "Link",
             "options": "User", "reqd": 1, "in_list_view": 1,
             "description": "Validate không trùng Ban soạn thảo (Phase sau)"},
            {"fieldname": "vai_tro", "label": "Vai trò", "fieldtype": "Select", "reqd": 1,
             "options": "Chủ tịch\nPhản biện 1\nPhản biện 2\nỦy viên thư ký\nỦy viên"},
            {"fieldname": "sec1", "label": "8 tiêu chí (BM08)", "fieldtype": "Section Break"},
            {"fieldname": "tieu_chi", "label": "Bảng tiêu chí", "fieldtype": "Table",
             "options": "VTTB Tham Dinh Tieu Chi", "reqd": 1},
            {"fieldname": "ket_luan", "label": "Kết luận thành viên", "fieldtype": "Select", "reqd": 1,
             "options": "Đạt\nĐạt có chỉnh sửa\nKhông đạt", "in_list_view": 1},
            {"fieldname": "tong_hop", "label": "Phần tổng hợp hội đồng (thư ký)", "fieldtype": "Small Text",
             "description": "Số phiếu từng loại + kết luận Chủ tịch + biên bản đính kèm"},
            {"fieldname": "bien_ban_hop", "label": "Biên bản họp", "fieldtype": "Attach"},
        ],
        "permissions": _std_perms(["VTTB QLKH Manager", "VTTB CM Expert"]),
    })


def run():
    _build_quyet_dinh()
    _build_chuong_trinh()
    _build_tai_lieu()
    _build_phieu_tham_dinh()
    frappe.db.commit()
    for dt in ["VTTB Quyet Dinh", "VTTB Chuong Trinh", "VTTB Bai Hoc",
               "VTTB Tai Lieu", "VTTB Phieu Tham Dinh", "VTTB Tham Dinh Tieu Chi"]:
        print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
