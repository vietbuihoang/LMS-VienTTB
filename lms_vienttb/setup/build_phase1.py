# Copyright (c) 2026, NIMEC and contributors
# Phase 1 builder: Roles + master-data DocTypes.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase1.run
# Idempotent: bỏ qua bản ghi đã tồn tại. Cần developer_mode=1 để DocType xuất ra file JSON.

import frappe

MODULE = "LMS VienTTB"

# 10 Role mới của Viện (Bảng 4.1 BA). desk_access=1 cho cán bộ.
ROLES = [
    "VTTB Vien Truong",
    "VTTB QLKH Manager",
    "VTTB DPO",
    "VTTB TTDT Manager",
    "VTTB Chu Nhiem Lop",
    "VTTB TCKT Ke Toan",
    "VTTB TCKT KTT",
    "VTTB HCTH Van Thu",
    "VTTB TCCB",
    "VTTB CM Expert",
]

# 8 mục minh chứng chuẩn GV (BM11)
MINH_CHUNG_MUC = [
    "Lý lịch khoa học",
    "Văn bằng/chứng chỉ chuyên môn",
    "Minh chứng ≥ 24 tháng kinh nghiệm",
    "Chứng nhận phương pháp dạy-học y học",
    "GPHN + chứng nhận PPDH lâm sàng (nếu dạy TH lâm sàng)",
    "Chuyên đề đăng ký giảng",
    "Thông tin thanh toán",
    "Bản cam kết",
]


def _ensure_roles():
    created = []
    for r in ROLES:
        if not frappe.db.exists("Role", r):
            frappe.get_doc({
                "doctype": "Role",
                "role_name": r,
                "desk_access": 1,
                "two_factor_auth": 0,
            }).insert(ignore_permissions=True)
            created.append(r)
    return created


def _std_perms(roles_extra=None):
    """Quyền cơ bản: System Manager full; thêm role nghiệp vụ read/write/create."""
    perms = [{"role": "System Manager", "read": 1, "write": 1, "create": 1,
              "delete": 1, "report": 1, "export": 1, "print": 1, "email": 1, "share": 1}]
    for role in (roles_extra or []):
        perms.append({"role": role, "read": 1, "write": 1, "create": 1,
                      "report": 1, "print": 1, "email": 1})
    return perms


def _make_doctype(spec):
    name = spec["name"]
    if frappe.db.exists("DocType", name):
        return None
    spec.setdefault("doctype", "DocType")
    spec.setdefault("module", MODULE)
    spec.setdefault("custom", 0)
    frappe.get_doc(spec).insert(ignore_permissions=True)
    return name


def _build_giang_vien():
    # Child: VTTB Giang Vien Minh Chung
    _make_doctype({
        "name": "VTTB Giang Vien Minh Chung",
        "istable": 1,
        "editable_grid": 1,
        "fields": [
            {"fieldname": "muc", "label": "Mục minh chứng", "fieldtype": "Data",
             "reqd": 1, "in_list_view": 1, "columns": 4},
            {"fieldname": "co", "label": "Có", "fieldtype": "Check", "in_list_view": 1, "columns": 1},
            {"fieldname": "file_dinh_kem", "label": "File đính kèm", "fieldtype": "Attach",
             "in_list_view": 1, "columns": 3},
            {"fieldname": "ghi_chu", "label": "Ghi chú", "fieldtype": "Small Text"},
        ],
        "permissions": [],
    })

    # Master: VTTB Giang Vien (danh bạ giảng viên — BM11)
    _make_doctype({
        "name": "VTTB Giang Vien",
        "naming_rule": "By fieldname",
        "autoname": "field:ma_gv",
        "title_field": "ho_ten",
        "track_changes": 1,
        "track_views": 1,
        "allow_rename": 1,
        "fields": [
            {"fieldname": "sec_co_ban", "label": "Thông tin cơ bản", "fieldtype": "Section Break"},
            {"fieldname": "ma_gv", "label": "Mã giảng viên", "fieldtype": "Data", "reqd": 1,
             "unique": 1, "in_list_view": 1, "description": "GV-CH-### (cơ hữu) / GV-TG-### (thỉnh giảng)"},
            {"fieldname": "ho_ten", "label": "Họ tên", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
            {"fieldname": "hoc_ham_hoc_vi", "label": "Học hàm/học vị", "fieldtype": "Data"},
            {"fieldname": "col_cb", "fieldtype": "Column Break"},
            {"fieldname": "loai_gv", "label": "Loại", "fieldtype": "Select",
             "options": "Cơ hữu\nThỉnh giảng", "reqd": 1, "in_list_view": 1},
            {"fieldname": "don_vi", "label": "Đơn vị công tác", "fieldtype": "Data", "reqd": 1},
            {"fieldname": "trinh_do", "label": "Trình độ chuyên môn", "fieldtype": "Select",
             "options": "Trung cấp\nCao đẳng\nĐại học\nThạc sĩ\nChuyên khoa I\nChuyên khoa II\nTiến sĩ"},

            {"fieldname": "sec_chuyen_de", "label": "Chuyên đề & minh chứng", "fieldtype": "Section Break"},
            {"fieldname": "chuyen_de", "label": "Nhóm chuyên đề đăng ký giảng", "fieldtype": "Small Text",
             "description": "Đối chiếu khi phân công khóa (BM10)"},
            {"fieldname": "minh_chung", "label": "Checklist minh chứng đạt chuẩn (BM11)",
             "fieldtype": "Table", "options": "VTTB Giang Vien Minh Chung", "reqd": 1},

            {"fieldname": "sec_trang_thai", "label": "Trạng thái & xác nhận", "fieldtype": "Section Break"},
            {"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select",
             "options": "Chờ duyệt\nĐạt chuẩn\nTạm dừng\nLoại khỏi danh bạ",
             "default": "Chờ duyệt", "reqd": 1, "in_list_view": 1},
            {"fieldname": "tccb_xac_nhan", "label": "TCCB xác nhận (cơ hữu)", "fieldtype": "Check"},
            {"fieldname": "tccb_nguoi", "label": "Người xác nhận (TCCB)", "fieldtype": "Link",
             "options": "User", "depends_on": "eval:doc.tccb_xac_nhan"},
            {"fieldname": "col_ts", "fieldtype": "Column Break"},
            {"fieldname": "diem_danh_gia_tb", "label": "Điểm đánh giá trung bình", "fieldtype": "Float",
             "read_only": 1, "description": "Tự cập nhật từ BM33 sau mỗi khóa"},
            {"fieldname": "ngay_cap_nhat_ho_so", "label": "Ngày cập nhật hồ sơ gần nhất",
             "fieldtype": "Date", "reqd": 1},

            {"fieldname": "sec_tt", "label": "Thông tin thanh toán (hạn chế)", "fieldtype": "Section Break"},
            {"fieldname": "thong_tin_thanh_toan", "label": "TK ngân hàng / MST cá nhân",
             "fieldtype": "Small Text", "permlevel": 1,
             "description": "permlevel 1 — chỉ TCKT đọc (FR-21)"},

            {"fieldname": "instructor", "label": "Liên kết Instructor (Education)", "fieldtype": "Link",
             "options": "Instructor", "description": "Để xếp lịch Course Schedule"},
        ],
        "permissions": _std_perms(["VTTB TTDT Manager", "VTTB QLKH Manager", "VTTB TCCB"]),
    })


def run():
    created_roles = _ensure_roles()
    _build_giang_vien()
    frappe.db.commit()
    print("ROLES_CREATED:", created_roles or "(đã có sẵn)")
    print("DOCTYPE VTTB Giang Vien exists:", bool(frappe.db.exists("DocType", "VTTB Giang Vien")))
    print("DOCTYPE child exists:", bool(frappe.db.exists("DocType", "VTTB Giang Vien Minh Chung")))
