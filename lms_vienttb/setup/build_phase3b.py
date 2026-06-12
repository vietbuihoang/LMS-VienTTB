# Copyright (c) 2026, NIMEC and contributors
# Phase 3b: FR-18 Hợp đồng đào tạo đặt hàng (BM51) + WF-10 + link hop_dong trên trục Khoa.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase3b.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1d import _make_workflow


def _build_hop_dong():
	_make_doctype({
		"name": "VTTB Hop Dong Dao Tao",
		"naming_rule": "By fieldname", "autoname": "field:so_hop_dong",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "so_hop_dong", "label": "Số hợp đồng", "fieldtype": "Data", "reqd": 1,
			 "unique": 1, "in_list_view": 1},
			{"fieldname": "ben_dat_hang", "label": "Bên đặt hàng (ĐVC)", "fieldtype": "Data",
			 "reqd": 1, "in_list_view": 1},
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "in_list_view": 1},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "gia_tri", "label": "Giá trị hợp đồng", "fieldtype": "Currency"},
			{"fieldname": "ngay_ky", "label": "Ngày ký", "fieldtype": "Date"},
			{"fieldname": "trang_thai_thuc_hien", "label": "Trạng thái", "fieldtype": "Select",
			 "options": "Đàm phán\nĐã ký\nThực hiện\nNghiệm thu\nThanh lý", "default": "Đàm phán"},
			{"fieldname": "sec1", "label": "Điều khoản chuẩn", "fieldtype": "Section Break"},
			{"fieldname": "dieu_kien_cap_cc", "label": "Điều kiện cấp chứng chỉ", "fieldtype": "Small Text",
			 "default": "Học viên phải tham dự ≥ 80% và đạt kiểm tra; không cam kết tỷ lệ được cấp."},
			{"fieldname": "file_hop_dong", "label": "File hợp đồng", "fieldtype": "Attach"},
		],
		"permissions": _std_perms(["VTTB TTDT Manager", "VTTB TCKT Ke Toan", "VTTB QLKH Manager",
		                           "VTTB Vien Truong"]),
	})


def _add_hop_dong_to_khoa():
	"""Thêm trường link hop_dong vào trục VTTB Khoa Dao Tao (sau khi đã có DocType hợp đồng)."""
	dt = frappe.get_doc("DocType", "VTTB Khoa Dao Tao")
	if any(f.fieldname == "hop_dong" for f in dt.fields):
		return
	new_field = dt.append("fields", {
		"fieldname": "hop_dong", "label": "Hợp đồng đặt hàng (A6)", "fieldtype": "Link",
		"options": "VTTB Hop Dong Dao Tao",
		"description": "Bắt buộc với khóa loại A6 trước khi khai giảng",
	})
	# chèn ngay sau loai_van_ban_xn rồi đánh lại idx
	idx = next((i for i, f in enumerate(dt.fields) if f.fieldname == "loai_van_ban_xn"), len(dt.fields) - 1)
	dt.fields.remove(new_field)
	dt.fields.insert(idx + 1, new_field)
	for i, f in enumerate(dt.fields):
		f.idx = i + 1
	dt.save(ignore_permissions=True)


def _wf10():
	return _make_workflow("WF-10 Hop Dong", "VTTB Hop Dong Dao Tao", [
		{"state": "Đàm phán", "doc_status": "0", "allow_edit": "VTTB TTDT Manager", "style": "Warning"},
		{"state": "Rà soát pháp lý", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "Trình ký", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Info"},
		{"state": "Đã ký", "doc_status": "1", "allow_edit": "VTTB TTDT Manager", "style": "Success"},
	], [
		{"state": "Đàm phán", "action": "Rà soát pháp lý", "next_state": "Rà soát pháp lý", "allowed": "VTTB TTDT Manager"},
		{"state": "Rà soát pháp lý", "action": "Trình ký", "next_state": "Trình ký", "allowed": "VTTB QLKH Manager"},
		{"state": "Trình ký", "action": "Ký hợp đồng", "next_state": "Đã ký", "allowed": "VTTB Vien Truong"},
	])


def run():
	_build_hop_dong()
	_add_hop_dong_to_khoa()
	print("WF-10:", _wf10())
	frappe.db.commit()
	print("DOCTYPE VTTB Hop Dong Dao Tao =>", bool(frappe.db.exists("DocType", "VTTB Hop Dong Dao Tao")))
	print("Field hop_dong on Khoa =>", bool(frappe.get_meta("VTTB Khoa Dao Tao").get_field("hop_dong")))
