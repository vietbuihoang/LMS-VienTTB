# Copyright (c) 2026, NIMEC and contributors
# Phase 4c: FR-17 Báo cáo hoạt động đào tạo năm (BM45) — tự tổng hợp từ sổ cấp & khóa.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase4c.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms


def run():
	_make_doctype({
		"name": "VTTB Bao Cao Nam",
		"naming_rule": "Expression", "autoname": "format:BCN-{nam}",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "nam", "label": "Năm báo cáo", "fieldtype": "Int", "reqd": 1, "unique": 1, "in_list_view": 1},
			{"fieldname": "noi_nhan", "label": "Nơi nhận", "fieldtype": "Data", "default": "Cục KHCN&ĐT - Bộ Y tế"},
			{"fieldname": "sec1", "label": "Số liệu tự tổng hợp", "fieldtype": "Section Break"},
			{"fieldname": "tong_so_khoa", "label": "Tổng số khóa", "fieldtype": "Int", "read_only": 1, "in_list_view": 1},
			{"fieldname": "tong_cc", "label": "Tổng văn bản đã cấp", "fieldtype": "Int", "read_only": 1, "in_list_view": 1},
			{"fieldname": "tong_c1", "label": "C1 (Chứng chỉ ĐTLT)", "fieldtype": "Int", "read_only": 1},
			{"fieldname": "tong_c2_c3", "label": "C2/C3 (GCN)", "fieldtype": "Int", "read_only": 1},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "tong_c4", "label": "C4 (Giấy xác nhận)", "fieldtype": "Int", "read_only": 1},
			{"fieldname": "tong_thu_hoi", "label": "Đã thu hồi", "fieldtype": "Int", "read_only": 1},
			{"fieldname": "sec2", "label": "Nội dung báo cáo (5 phần TT 26/2020)", "fieldtype": "Section Break"},
			{"fieldname": "noi_dung", "label": "Nội dung", "fieldtype": "Text Editor"},
			{"fieldname": "so_qd", "label": "Số văn bản phát hành", "fieldtype": "Data"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB Vien Truong"]),
	})
	frappe.db.commit()
	print("DOCTYPE VTTB Bao Cao Nam =>", bool(frappe.db.exists("DocType", "VTTB Bao Cao Nam")))
