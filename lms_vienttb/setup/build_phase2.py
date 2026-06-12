# Copyright (c) 2026, NIMEC and contributors
# Phase 2a: FR-01 Kế hoạch đào tạo năm (BM02) + child + WF-01.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1c import LOAI_HINH
from lms_vienttb.setup.build_phase1d import _make_workflow


def _build_ke_hoach():
	# Child: danh mục khóa dự kiến (BM02)
	_make_doctype({
		"name": "VTTB Ke Hoach Khoa Item",
		"istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "ten_khoa", "label": "Tên khóa", "fieldtype": "Data", "reqd": 1,
			 "in_list_view": 1, "columns": 3},
			{"fieldname": "loai_hinh", "label": "Loại hình", "fieldtype": "Select",
			 "options": LOAI_HINH, "in_list_view": 1, "columns": 2},
			{"fieldname": "so_khoa", "label": "Số khóa", "fieldtype": "Int", "columns": 1},
			{"fieldname": "so_hv", "label": "Số HV/khóa", "fieldtype": "Int", "columns": 1},
			{"fieldname": "so_tiet", "label": "Số tiết", "fieldtype": "Int", "columns": 1},
			{"fieldname": "muc_thu_du_kien", "label": "Mức thu dự kiến", "fieldtype": "Currency",
			 "in_list_view": 1, "columns": 2},
			{"fieldname": "quy_dia_diem", "label": "Quý – địa điểm", "fieldtype": "Data"},
			{"fieldname": "don_vi_phu_trach", "label": "Đơn vị phụ trách", "fieldtype": "Data"},
			{"fieldname": "xac_nhan_tckt", "label": "TCKT xác nhận", "fieldtype": "Check", "columns": 1},
		],
		"permissions": [],
	})
	# BM02 — Kế hoạch đào tạo năm
	_make_doctype({
		"name": "VTTB Ke Hoach Dao Tao Nam",
		"naming_rule": "Expression", "autoname": "format:KHN-{nam}",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "nam", "label": "Năm kế hoạch", "fieldtype": "Int", "reqd": 1, "unique": 1,
			 "in_list_view": 1},
			{"fieldname": "muc_tieu", "label": "Mục tiêu năm", "fieldtype": "Small Text", "reqd": 1,
			 "description": "Số khóa, số HV, khóa xây chương trình mới"},
			{"fieldname": "sec1", "label": "Đánh giá năm trước", "fieldtype": "Section Break"},
			{"fieldname": "danh_gia_nam_truoc", "label": "Đánh giá kết quả năm trước",
			 "fieldtype": "Text Editor", "reqd": 1,
			 "description": "Số khóa, số HV, số CC/GCN, doanh thu – chi phí, tồn tại"},
			{"fieldname": "sec2", "label": "Danh mục khóa dự kiến", "fieldtype": "Section Break"},
			{"fieldname": "danh_muc_khoa", "label": "Danh mục khóa", "fieldtype": "Table",
			 "options": "VTTB Ke Hoach Khoa Item", "reqd": 1},
			{"fieldname": "nguon_luc", "label": "Nguồn lực", "fieldtype": "Small Text",
			 "description": "GV, phòng học/TH, thiết bị, nhu cầu bổ sung"},
			{"fieldname": "du_toan_tong", "label": "Dự toán thu – chi tổng thể (TCKT)", "fieldtype": "Attach"},
			{"fieldname": "bien_ban_hoi_dong", "label": "Biên bản Hội đồng KH&ĐT", "fieldtype": "Attach"},
			{"fieldname": "sec3", "label": "Phê duyệt & công khai", "fieldtype": "Section Break"},
			{"fieldname": "so_qd_phe_duyet", "label": "Số QĐ phê duyệt", "fieldtype": "Data"},
			{"fieldname": "ngay_qd", "label": "Ngày QĐ", "fieldtype": "Date"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "url_cong_khai", "label": "Bằng chứng công khai (URL)", "fieldtype": "Data",
			 "description": "Tự ghi khi publish (QT34)"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB TCKT Ke Toan", "VTTB Vien Truong"]),
	})


def _wf01():
	states = [
		{"state": "Dự thảo", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Warning"},
		{"state": "Lấy ý kiến", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "Thẩm định Hội đồng", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "Trình VT", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Info"},
		{"state": "Đã phê duyệt", "doc_status": "1", "allow_edit": "VTTB Vien Truong", "style": "Success"},
	]
	transitions = [
		{"state": "Dự thảo", "action": "Lấy ý kiến", "next_state": "Lấy ý kiến", "allowed": "VTTB QLKH Manager"},
		{"state": "Lấy ý kiến", "action": "Họp Hội đồng", "next_state": "Thẩm định Hội đồng", "allowed": "VTTB QLKH Manager"},
		{"state": "Thẩm định Hội đồng", "action": "Trình VT", "next_state": "Trình VT", "allowed": "VTTB QLKH Manager"},
		{"state": "Trình VT", "action": "Phê duyệt", "next_state": "Đã phê duyệt", "allowed": "VTTB Vien Truong"},
	]
	return _make_workflow("WF-01 Ke Hoach Nam", "VTTB Ke Hoach Dao Tao Nam", states, transitions)


def run():
	_build_ke_hoach()
	print("WF-01:", _wf01())
	frappe.db.commit()
	for dt in ["VTTB Ke Hoach Dao Tao Nam", "VTTB Ke Hoach Khoa Item"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
