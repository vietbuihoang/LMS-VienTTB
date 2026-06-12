# Copyright (c) 2026, NIMEC and contributors
# Phase 2d: FR-11 Xét hoàn thành (BM28) + child + WF-07.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2d.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1d import _make_workflow

KET_LUAN = ("Đủ điều kiện cấp C1\nĐủ điều kiện cấp C3 (kèm giờ tín chỉ)\n"
            "Chỉ cấp C4\nKhông cấp")


def _build_xet_hoan_thanh():
	# Child: từng học viên với 4 điều kiện tự kiểm
	_make_doctype({
		"name": "VTTB Xet Hoan Thanh Item",
		"istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "dang_ky", "label": "Đăng ký HV", "fieldtype": "Link",
			 "options": "VTTB Dang Ky Hoc Vien", "in_list_view": 1, "columns": 2},
			{"fieldname": "ho_ten", "label": "Họ tên", "fieldtype": "Data", "reqd": 1,
			 "in_list_view": 1, "columns": 2},
			{"fieldname": "dk_thuoc_ds", "label": "ĐK1: Thuộc DS lớp", "fieldtype": "Check",
			 "in_list_view": 1, "columns": 1},
			{"fieldname": "ty_le_tham_du", "label": "Tỷ lệ tham dự", "fieldtype": "Percent", "columns": 1},
			{"fieldname": "dk_tham_du", "label": "ĐK2: Tham dự ≥80% + TH", "fieldtype": "Check",
			 "in_list_view": 1, "columns": 1},
			{"fieldname": "diem", "label": "Điểm", "fieldtype": "Float", "columns": 1},
			{"fieldname": "dk_dat_kiem_tra", "label": "ĐK3: Đạt kiểm tra", "fieldtype": "Check",
			 "in_list_view": 1, "columns": 1},
			{"fieldname": "dk_hoan_phi", "label": "ĐK4: Hoàn thành học phí", "fieldtype": "Check",
			 "in_list_view": 1, "columns": 1},
			{"fieldname": "ket_luan", "label": "Kết luận", "fieldtype": "Select", "options": KET_LUAN,
			 "in_list_view": 1, "columns": 2},
		],
		"permissions": [],
	})
	# BM28 — Danh sách đủ điều kiện cấp
	_make_doctype({
		"name": "VTTB Xet Hoan Thanh",
		"naming_rule": "Expression (old style)", "autoname": "XHT-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ngay_xet", "label": "Ngày xét", "fieldtype": "Date", "in_list_view": 1},
			{"fieldname": "sec1", "label": "Danh sách xét (4 điều kiện tự kiểm)", "fieldtype": "Section Break"},
			{"fieldname": "danh_sach", "label": "Danh sách học viên", "fieldtype": "Table",
			 "options": "VTTB Xet Hoan Thanh Item", "reqd": 1},
		],
		"permissions": _std_perms(["VTTB Chu Nhiem Lop", "VTTB TTDT Manager", "VTTB QLKH Manager",
		                           "VTTB Vien Truong"]),
	})


def _wf07():
	return _make_workflow("WF-07 Xet Hoan Thanh", "VTTB Xet Hoan Thanh", [
		{"state": "Dự thảo", "doc_status": "0", "allow_edit": "VTTB Chu Nhiem Lop", "style": "Warning"},
		{"state": "QLKH thẩm tra", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "Trình VT", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Info"},
		{"state": "Đã phê duyệt", "doc_status": "1", "allow_edit": "VTTB Vien Truong", "style": "Success"},
		{"state": "Trả hồ sơ", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Danger"},
	], [
		{"state": "Dự thảo", "action": "Trình thẩm tra", "next_state": "QLKH thẩm tra", "allowed": "VTTB Chu Nhiem Lop"},
		{"state": "QLKH thẩm tra", "action": "Trình VT", "next_state": "Trình VT", "allowed": "VTTB QLKH Manager"},
		{"state": "QLKH thẩm tra", "action": "Trả hồ sơ", "next_state": "Trả hồ sơ", "allowed": "VTTB QLKH Manager"},
		{"state": "Trình VT", "action": "Phê duyệt", "next_state": "Đã phê duyệt", "allowed": "VTTB Vien Truong"},
		{"state": "Trả hồ sơ", "action": "Sửa lại", "next_state": "Dự thảo", "allowed": "VTTB Chu Nhiem Lop"},
	])


def run():
	_build_xet_hoan_thanh()
	print("WF-07:", _wf07())
	frappe.db.commit()
	for dt in ["VTTB Xet Hoan Thanh", "VTTB Xet Hoan Thanh Item"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
