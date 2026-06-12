# Copyright (c) 2026, NIMEC and contributors
# Phase 4a: FR-13 Hội thảo (trần tiết 4/8) + FR-16 DLCN (BM42/43 yêu cầu chủ thể, BM44 sự cố) + WF-09.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase4.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1d import _make_workflow


def _build_hoi_thao():
	_make_doctype({
		"name": "VTTB Hoi Thao Dai Bieu",
		"istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "ho_ten", "label": "Họ tên", "fieldtype": "Data", "reqd": 1, "in_list_view": 1, "columns": 3},
			{"fieldname": "don_vi", "label": "Đơn vị", "fieldtype": "Data", "in_list_view": 1, "columns": 3},
			{"fieldname": "vai_tro", "label": "Vai trò", "fieldtype": "Select",
			 "options": "Chủ trì\nBáo cáo\nTham dự", "reqd": 1, "in_list_view": 1, "columns": 2},
			{"fieldname": "so_tiet", "label": "Số tiết quy đổi", "fieldtype": "Int", "in_list_view": 1, "columns": 2},
			{"fieldname": "co_mat", "label": "Có mặt (vào-ra)", "fieldtype": "Check", "columns": 1},
		],
		"permissions": [],
	})
	# QT32 — Hội thảo/tọa đàm có cấp GCN (A5)
	_make_doctype({
		"name": "VTTB Hoi Thao",
		"naming_rule": "Expression (old style)", "autoname": "HT-.#####",
		"title_field": "ten_su_kien",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "ten_su_kien", "label": "Tên sự kiện", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "chu_de", "label": "Chủ đề", "fieldtype": "Small Text"},
			{"fieldname": "tu_ngay", "label": "Từ ngày", "fieldtype": "Date"},
			{"fieldname": "den_ngay", "label": "Đến ngày", "fieldtype": "Date"},
			{"fieldname": "dia_diem", "label": "Địa điểm", "fieldtype": "Data"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "so_tiet_quy_doi", "label": "Số tiết quy đổi dự kiến", "fieldtype": "Int"},
			{"fieldname": "da_thong_bao_byt", "label": "Đã gửi thông báo Bộ Y tế (PL IV TT 32/2023)",
			 "fieldtype": "Check", "description": "Chưa tick không cho mở đăng ký (KTYK)"},
			{"fieldname": "sec1", "label": "Đại biểu (điểm danh vào-ra)", "fieldtype": "Section Break"},
			{"fieldname": "dai_bieu", "label": "Danh sách đại biểu", "fieldtype": "Table",
			 "options": "VTTB Hoi Thao Dai Bieu"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB TTDT Manager", "VTTB CM Expert"]),
	})


def _build_dlcn():
	# BM42 (yêu cầu) + BM43 (biên bản xử lý)
	_make_doctype({
		"name": "VTTB Yeu Cau Chu The",
		"naming_rule": "Expression (old style)", "autoname": "YCCT-.#####",
		"track_changes": 1, "track_views": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "chu_the", "label": "Chủ thể dữ liệu", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "loai_yeu_cau", "label": "Loại yêu cầu", "fieldtype": "Select", "reqd": 1, "in_list_view": 1,
			 "options": ("Cung cấp bản sao\nChỉnh sửa\nXóa\nRút đồng ý\nHạn chế xử lý\nPhản đối xử lý")},
			{"fieldname": "noi_dung", "label": "Nội dung yêu cầu", "fieldtype": "Small Text"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "xac_minh_danh_tinh", "label": "Đã xác minh danh tính", "fieldtype": "Check"},
			{"fieldname": "ket_qua", "label": "Kết quả xử lý", "fieldtype": "Select",
			 "options": "\nHoàn tất\nTừ chối", "in_list_view": 1},
			{"fieldname": "can_cu_tu_choi", "label": "Căn cứ từ chối (Điều 19 Luật 91/2025)",
			 "fieldtype": "Small Text", "depends_on": "eval:doc.ket_qua=='Từ chối'",
			 "description": "Bắt buộc khi từ chối"},
			{"fieldname": "pham_vi_he_thong", "label": "Phạm vi hệ thống tác động", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB DPO", "VTTB QLKH Manager", "VTTB Vien Truong"]),
	})
	# BM44 — Sự cố DLCN/ATTT (đồng hồ 24 giờ)
	_make_doctype({
		"name": "VTTB Su Co DLCN",
		"naming_rule": "Expression (old style)", "autoname": "SCDL-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "loai_su_co", "label": "Loại sự cố", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "thoi_diem_phat_hien", "label": "Thời điểm phát hiện", "fieldtype": "Datetime"},
			{"fieldname": "he_thong_anh_huong", "label": "Hệ thống/tệp ảnh hưởng", "fieldtype": "Small Text"},
			{"fieldname": "so_chu_the", "label": "Số chủ thể ước tính", "fieldtype": "Int"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "co_nhay_cam", "label": "Có dữ liệu nhạy cảm", "fieldtype": "Check"},
			{"fieldname": "muc_do", "label": "Mức độ", "fieldtype": "Select",
			 "options": "Thấp\nTrung bình\nCao\nNghiêm trọng", "in_list_view": 1},
			{"fieldname": "bao_cao_vt", "label": "Đã báo VT (24 giờ)", "fieldtype": "Check"},
			{"fieldname": "bao_cao_co_quan", "label": "Đã báo cơ quan chuyên trách", "fieldtype": "Check"},
			{"fieldname": "sec1", "label": "Biện pháp", "fieldtype": "Section Break"},
			{"fieldname": "bien_phap_tuc_thoi", "label": "Biện pháp tức thời", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB DPO", "VTTB QLKH Manager", "VTTB Vien Truong"]),
	})


def _wf09():
	return _make_workflow("WF-09 Yeu Cau Chu The", "VTTB Yeu Cau Chu The", [
		{"state": "Tiếp nhận", "doc_status": "0", "allow_edit": "VTTB DPO", "style": "Warning"},
		{"state": "Xác minh danh tính", "doc_status": "0", "allow_edit": "VTTB DPO"},
		{"state": "Đang xử lý", "doc_status": "0", "allow_edit": "VTTB DPO", "style": "Info"},
		{"state": "Hoàn tất", "doc_status": "1", "allow_edit": "VTTB QLKH Manager", "style": "Success"},
		{"state": "Từ chối", "doc_status": "1", "allow_edit": "VTTB QLKH Manager", "style": "Danger"},
	], [
		{"state": "Tiếp nhận", "action": "Xác minh", "next_state": "Xác minh danh tính", "allowed": "VTTB DPO"},
		{"state": "Xác minh danh tính", "action": "Xử lý", "next_state": "Đang xử lý", "allowed": "VTTB DPO"},
		{"state": "Đang xử lý", "action": "Hoàn tất", "next_state": "Hoàn tất", "allowed": "VTTB QLKH Manager"},
		{"state": "Đang xử lý", "action": "Từ chối", "next_state": "Từ chối", "allowed": "VTTB QLKH Manager"},
	])


def run():
	_build_hoi_thao()
	_build_dlcn()
	print("WF-09:", _wf09())
	frappe.db.commit()
	for dt in ["VTTB Hoi Thao", "VTTB Hoi Thao Dai Bieu", "VTTB Yeu Cau Chu The", "VTTB Su Co DLCN"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
