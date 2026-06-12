# Copyright (c) 2026, NIMEC and contributors
# Bổ sung FR-12: VTTB Cap Lai Dieu Chinh (BM31).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2e2.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms


def run():
	_make_doctype({
		"name": "VTTB Cap Lai Dieu Chinh",
		"naming_rule": "Expression (old style)", "autoname": "CLDC-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "so_cap_goc", "label": "Số hiệu gốc (trong sổ cấp)", "fieldtype": "Link",
			 "options": "VTTB So Cap", "reqd": 1, "in_list_view": 1,
			 "description": "Bắt buộc đối chiếu sổ cấp — chống hợp pháp hóa chứng chỉ giả"},
			{"fieldname": "loai", "label": "Loại", "fieldtype": "Select",
			 "options": "Cấp lại\nĐiều chỉnh", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ly_do", "label": "Lý do", "fieldtype": "Small Text", "reqd": 1},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "so_hieu_moi", "label": "Số hiệu mới (dẫn chiếu số cũ)", "fieldtype": "Data"},
			{"fieldname": "noi_dung_dieu_chinh", "label": "Nội dung điều chỉnh", "fieldtype": "Small Text",
			 "depends_on": "eval:doc.loai=='Điều chỉnh'"},
			{"fieldname": "minh_chung", "label": "Minh chứng (BM31)", "fieldtype": "Attach"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB HCTH Van Thu", "VTTB Vien Truong"]),
	})
	frappe.db.commit()
	print("DOCTYPE VTTB Cap Lai Dieu Chinh =>", bool(frappe.db.exists("DocType", "VTTB Cap Lai Dieu Chinh")))
