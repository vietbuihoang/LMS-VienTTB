# Copyright (c) 2026, NIMEC and contributors
# Phase 2e: FR-12 Chứng chỉ & sổ cấp — VTTB So Cap (BM30), VTTB Thu Hoi (BM32) + WF-08.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2e.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1d import _make_workflow


def _build_so_cap():
	# BM30 — mỗi bản ghi = 1 văn bản C1–C5 đã cấp; tập hợp = Sổ cấp (lưu vĩnh viễn, cấm xóa)
	_make_doctype({
		"name": "VTTB So Cap",
		"naming_rule": "By fieldname", "autoname": "field:so_hieu",
		"title_field": "ho_ten",
		"track_changes": 1, "track_views": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "sec1", "label": "Số hiệu & loại", "fieldtype": "Section Break"},
			{"fieldname": "so_hieu", "label": "Số hiệu", "fieldtype": "Data", "read_only": 1, "unique": 1,
			 "in_list_view": 1, "description": "[STT]/[Năm]/[Mã ĐTLT]-CC — tự cấp (mã ĐTLT chờ OI-01)"},
			{"fieldname": "so_vao_so", "label": "Số vào sổ", "fieldtype": "Int", "read_only": 1, "in_list_view": 1},
			{"fieldname": "nam", "label": "Năm", "fieldtype": "Int", "in_list_view": 1},
			{"fieldname": "loai", "label": "Loại văn bản", "fieldtype": "Select",
			 "options": "C1\nC2\nC3\nC4\nC5", "reqd": 1, "in_list_view": 1},
			{"fieldname": "nguon", "label": "Nguồn", "fieldtype": "Select",
			 "options": "Khóa đào tạo\nHội thảo", "default": "Khóa đào tạo"},
			{"fieldname": "sec2", "label": "Người được cấp", "fieldtype": "Section Break"},
			{"fieldname": "ho_ten", "label": "Họ tên", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ngay_sinh", "label": "Ngày sinh", "fieldtype": "Date"},
			{"fieldname": "don_vi", "label": "Đơn vị", "fieldtype": "Data"},
			{"fieldname": "col2", "fieldtype": "Column Break"},
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link", "options": "VTTB Khoa Dao Tao"},
			{"fieldname": "ten_khoa", "label": "Tên khóa", "fieldtype": "Data"},
			{"fieldname": "so_tiet", "label": "Số tiết", "fieldtype": "Int"},
			{"fieldname": "gio_tin_chi", "label": "Giờ tín chỉ (C3)", "fieldtype": "Float"},
			{"fieldname": "sec3", "label": "Nguồn & trạng thái", "fieldtype": "Section Break"},
			{"fieldname": "xet_hoan_thanh", "label": "Xét hoàn thành (BM28)", "fieldtype": "Link",
			 "options": "VTTB Xet Hoan Thanh"},
			{"fieldname": "ngay_duyet_bm28", "label": "Ngày duyệt BM28", "fieldtype": "Date"},
			{"fieldname": "trang_thai", "label": "Trạng thái phát", "fieldtype": "Select",
			 "options": "Chờ phát\nIn - soát kép\nĐã ký đóng dấu\nĐã phát\nĐã cấp lại\nĐã điều chỉnh\nĐã thu hồi",
			 "default": "Chờ phát", "in_list_view": 1},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB HCTH Van Thu", "VTTB Vien Truong"]),
	})


def _build_thu_hoi():
	# BM32 — Biên bản thu hồi/hủy chứng chỉ
	_make_doctype({
		"name": "VTTB Thu Hoi",
		"naming_rule": "Expression (old style)", "autoname": "TH-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "so_cap", "label": "Số hiệu thu hồi", "fieldtype": "Link", "options": "VTTB So Cap",
			 "reqd": 1, "in_list_view": 1},
			{"fieldname": "ly_do", "label": "Lý do thu hồi", "fieldtype": "Select", "reqd": 1, "in_list_view": 1,
			 "options": ("Cấp sai đối tượng\nGian lận\nNội dung sai không điều chỉnh được\nVượt phạm vi")},
			{"fieldname": "quyet_dinh", "label": "Quyết định thu hồi", "fieldtype": "Link",
			 "options": "VTTB Quyet Dinh"},
			{"fieldname": "ngay", "label": "Ngày", "fieldtype": "Date"},
			{"fieldname": "mo_ta", "label": "Mô tả", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB Vien Truong"]),
	})


def _wf08():
	return _make_workflow("WF-08 So Cap", "VTTB So Cap", [
		{"state": "Chờ phát", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Warning"},
		{"state": "In - soát kép", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "Đã ký đóng dấu", "doc_status": "0", "allow_edit": "VTTB HCTH Van Thu"},
		{"state": "Đã phát", "doc_status": "1", "allow_edit": "VTTB QLKH Manager", "style": "Success"},
	], [
		{"state": "Chờ phát", "action": "Chuyển in", "next_state": "In - soát kép", "allowed": "VTTB QLKH Manager"},
		{"state": "In - soát kép", "action": "Ký đóng dấu", "next_state": "Đã ký đóng dấu", "allowed": "VTTB HCTH Van Thu"},
		{"state": "Đã ký đóng dấu", "action": "Phát", "next_state": "Đã phát", "allowed": "VTTB QLKH Manager"},
	])


def run():
	_build_so_cap()
	_build_thu_hoi()
	print("WF-08:", _wf08())
	frappe.db.commit()
	for dt in ["VTTB So Cap", "VTTB Thu Hoi"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
