# Copyright (c) 2026, NIMEC and contributors
# Phase 2b: FR-05 Tuyển sinh — Thông báo, Đăng ký (BM14), Đồng ý DLCN (BM40), Công văn cử (BM15) + WF-04/05.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2b.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1d import _make_workflow


def _build_consent():
	# BM40 — Đồng ý xử lý DLCN (5 mục đích riêng biệt)
	_make_doctype({
		"name": "VTTB Dong Y DLCN",
		"naming_rule": "Expression (old style)", "autoname": "DY-.#####",
		"track_changes": 1, "track_views": 1,
		"fields": [
			{"fieldname": "ho_ten", "label": "Họ tên chủ thể", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "cccd", "label": "CCCD", "fieldtype": "Data"},
			{"fieldname": "email", "label": "Email", "fieldtype": "Data", "in_list_view": 1},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "phien_ban_bm41", "label": "Phiên bản thông báo (BM41) đã đọc", "fieldtype": "Data", "reqd": 1},
			{"fieldname": "kenh", "label": "Kênh thu thập", "fieldtype": "Select",
			 "options": "Web Form\nGiấy\nEmail", "reqd": 1, "default": "Web Form"},
			{"fieldname": "thoi_diem", "label": "Thời điểm đồng ý", "fieldtype": "Datetime"},
			{"fieldname": "sec1", "label": "Đồng ý theo từng mục đích (Phần 7)", "fieldtype": "Section Break"},
			{"fieldname": "md_quan_ly_lop", "label": "MĐ1: Quản lý lớp học", "fieldtype": "Check", "default": 1},
			{"fieldname": "md_cong_khai_cc", "label": "MĐ2: Công khai 4 trường khi cấp chứng chỉ", "fieldtype": "Check"},
			{"fieldname": "md_khao_sat", "label": "MĐ3: Liên hệ khảo sát 3–6 tháng", "fieldtype": "Check"},
			{"fieldname": "col2", "fieldtype": "Column Break"},
			{"fieldname": "md_thong_tin_khoa_moi", "label": "MĐ4: Gửi thông tin khóa mới", "fieldtype": "Check"},
			{"fieldname": "md_du_lieu_suc_khoe", "label": "MĐ5: Dữ liệu sức khỏe (khi khóa yêu cầu)", "fieldtype": "Check"},
			{"fieldname": "file_scan", "label": "Bản ký scan (kênh giấy)", "fieldtype": "Attach"},
		],
		"permissions": _std_perms(["VTTB DPO", "VTTB QLKH Manager", "VTTB Chu Nhiem Lop"]),
	})


def _build_cong_van_cu():
	_make_doctype({
		"name": "VTTB Cong Van Cu Item",
		"istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "ho_ten", "label": "Họ tên", "fieldtype": "Data", "reqd": 1, "in_list_view": 1, "columns": 3},
			{"fieldname": "chuc_danh", "label": "Chức danh", "fieldtype": "Data", "in_list_view": 1, "columns": 3},
			{"fieldname": "sdt", "label": "SĐT", "fieldtype": "Data", "columns": 2},
			{"fieldname": "email", "label": "Email", "fieldtype": "Data", "columns": 3},
		],
		"permissions": [],
	})
	# BM15 — Công văn cử học viên
	_make_doctype({
		"name": "VTTB Cong Van Cu",
		"naming_rule": "Expression (old style)", "autoname": "CVC-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "don_vi_cu", "label": "Đơn vị cử", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "so_cong_van", "label": "Số công văn", "fieldtype": "Data", "in_list_view": 1},
			{"fieldname": "ngay_cong_van", "label": "Ngày công văn", "fieldtype": "Date"},
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link", "options": "VTTB Khoa Dao Tao"},
			{"fieldname": "cam_ket_thanh_toan", "label": "Cam kết thanh toán", "fieldtype": "Check"},
			{"fieldname": "sec1", "label": "Danh sách người được cử", "fieldtype": "Section Break"},
			{"fieldname": "danh_sach", "label": "Danh sách", "fieldtype": "Table", "options": "VTTB Cong Van Cu Item"},
			{"fieldname": "file_cong_van", "label": "File công văn", "fieldtype": "Attach"},
		],
		"permissions": _std_perms(["VTTB TTDT Manager", "VTTB Chu Nhiem Lop"]),
	})


def _build_dang_ky():
	# BM14 — Đăng ký học viên (nguồn Web Form)
	_make_doctype({
		"name": "VTTB Dang Ky Hoc Vien",
		"naming_rule": "Expression (old style)", "autoname": "HV-.#####",
		"title_field": "ho_ten",
		"track_changes": 1, "track_views": 1,
		"fields": [
			{"fieldname": "sec_kh", "label": "Khóa & định danh", "fieldtype": "Section Break"},
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ma_hv", "label": "Mã học viên", "fieldtype": "Data", "read_only": 1, "in_list_view": 1},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select", "default": "Mới",
			 "in_list_view": 1,
			 "options": "Mới\nChờ bổ sung\nHợp lệ\nĐủ điều kiện\nKhông đủ điều kiện\nDanh sách chờ\nĐã vào lớp\nĐã rút"},
			{"fieldname": "sec_hs", "label": "Hồ sơ học viên (BM14)", "fieldtype": "Section Break"},
			{"fieldname": "ho_ten", "label": "Họ tên", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ngay_sinh", "label": "Ngày sinh", "fieldtype": "Date"},
			{"fieldname": "gioi_tinh", "label": "Giới tính", "fieldtype": "Select", "options": "Nam\nNữ\nKhác"},
			{"fieldname": "cccd", "label": "CCCD", "fieldtype": "Data"},
			{"fieldname": "col_hs", "fieldtype": "Column Break"},
			{"fieldname": "don_vi", "label": "Đơn vị công tác", "fieldtype": "Data"},
			{"fieldname": "khoa_phong_chuc_danh", "label": "Khoa/phòng – chức danh", "fieldtype": "Data"},
			{"fieldname": "trinh_do", "label": "Trình độ", "fieldtype": "Data"},
			{"fieldname": "so_gphn", "label": "Số GPHN", "fieldtype": "Data",
			 "description": "Bắt buộc với khóa tính giờ tín chỉ (C3)"},
			{"fieldname": "sec_lh", "label": "Liên hệ & đăng ký", "fieldtype": "Section Break"},
			{"fieldname": "sdt", "label": "SĐT", "fieldtype": "Data"},
			{"fieldname": "email", "label": "Email", "fieldtype": "Data"},
			{"fieldname": "hinh_thuc_dang_ky", "label": "Hình thức đăng ký", "fieldtype": "Select",
			 "options": "Cá nhân\nĐơn vị cử", "default": "Cá nhân"},
			{"fieldname": "cong_van_cu", "label": "Công văn cử", "fieldtype": "Link", "options": "VTTB Cong Van Cu",
			 "depends_on": "eval:doc.hinh_thuc_dang_ky=='Đơn vị cử'"},
			{"fieldname": "col_lh", "fieldtype": "Column Break"},
			{"fieldname": "thong_tin_hoa_don", "label": "Thông tin xuất hóa đơn (sơ bộ)", "fieldtype": "Small Text"},
			{"fieldname": "sec_dlcn", "label": "Đồng ý dữ liệu cá nhân", "fieldtype": "Section Break"},
			{"fieldname": "dong_y_dlcn", "label": "Bản đồng ý DLCN (BM40)", "fieldtype": "Link",
			 "options": "VTTB Dong Y DLCN",
			 "description": "Bắt buộc — chặn lưu nếu thiếu (Phần 7 Điều 3)"},
		],
		"permissions": _std_perms(["VTTB Chu Nhiem Lop", "VTTB TTDT Manager", "VTTB QLKH Manager"]),
	})


def _build_thong_bao():
	# BM13 — Thông báo tuyển sinh
	_make_doctype({
		"name": "VTTB Thong Bao Tuyen Sinh",
		"naming_rule": "Expression (old style)", "autoname": "TBTS-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "so_van_ban", "label": "Số văn bản", "fieldtype": "Data"},
			{"fieldname": "ngay_phat_hanh", "label": "Ngày phát hành", "fieldtype": "Date"},
			{"fieldname": "han_dang_ky", "label": "Hạn đăng ký", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
			{"fieldname": "sec1", "label": "Nội dung (12 mục BM13)", "fieldtype": "Section Break"},
			{"fieldname": "noi_dung_12_muc", "label": "Nội dung thông báo", "fieldtype": "Text Editor"},
			{"fieldname": "url_cong_khai", "label": "Bằng chứng đăng web", "fieldtype": "Data"},
		],
		"permissions": _std_perms(["VTTB TTDT Manager", "VTTB QLKH Manager", "VTTB TCKT Ke Toan", "VTTB Vien Truong"]),
	})


def _wf04_05():
	_make_workflow("WF-04 Thong Bao Tuyen Sinh", "VTTB Thong Bao Tuyen Sinh", [
		{"state": "Dự thảo", "doc_status": "0", "allow_edit": "VTTB TTDT Manager", "style": "Warning"},
		{"state": "QLKH soát", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "TCKT soát mức thu", "doc_status": "0", "allow_edit": "VTTB TCKT Ke Toan"},
		{"state": "Đã đăng", "doc_status": "1", "allow_edit": "VTTB TTDT Manager", "style": "Success"},
	], [
		{"state": "Dự thảo", "action": "Trình soát", "next_state": "QLKH soát", "allowed": "VTTB TTDT Manager"},
		{"state": "QLKH soát", "action": "Đạt pháp lý", "next_state": "TCKT soát mức thu", "allowed": "VTTB QLKH Manager"},
		{"state": "TCKT soát mức thu", "action": "Ký phát hành", "next_state": "Đã đăng", "allowed": "VTTB TCKT Ke Toan"},
	])
	_make_workflow("WF-05 Dang Ky Hoc Vien", "VTTB Dang Ky Hoc Vien", [
		{"state": "Mới", "doc_status": "0", "allow_edit": "VTTB Chu Nhiem Lop", "style": "Warning"},
		{"state": "Hợp lệ", "doc_status": "0", "allow_edit": "VTTB Chu Nhiem Lop"},
		{"state": "Đủ điều kiện", "doc_status": "0", "allow_edit": "VTTB TTDT Manager", "style": "Success"},
		{"state": "Không đủ điều kiện", "doc_status": "0", "allow_edit": "VTTB TTDT Manager", "style": "Danger"},
	], [
		{"state": "Mới", "action": "Xác nhận hồ sơ", "next_state": "Hợp lệ", "allowed": "VTTB Chu Nhiem Lop"},
		{"state": "Hợp lệ", "action": "Đạt điều kiện", "next_state": "Đủ điều kiện", "allowed": "VTTB TTDT Manager"},
		{"state": "Hợp lệ", "action": "Không đạt", "next_state": "Không đủ điều kiện", "allowed": "VTTB TTDT Manager"},
	])


def run():
	_build_consent()
	_build_cong_van_cu()
	_build_dang_ky()
	_build_thong_bao()
	_wf04_05()
	frappe.db.commit()
	for dt in ["VTTB Dong Y DLCN", "VTTB Cong Van Cu", "VTTB Dang Ky Hoc Vien", "VTTB Thong Bao Tuyen Sinh"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
