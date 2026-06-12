# Copyright (c) 2026, NIMEC and contributors
# Phase 2c: FR-09 Tổ chức lớp (Biên bản lớp BM24, Nhật ký sự cố) + nền FR-10 (custom field
# cầu nối Education: Course Schedule, Student Attendance).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2c.run

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms

SU_CO_8 = (
	"Thay đổi lịch học\nThay giảng viên\nHủy lớp\nHọc viên vi phạm\n"
	"Mất/lộ dữ liệu (DLCN)\nSai hóa đơn\nSai chứng chỉ\nSự cố hậu cần/thiết bị"
)


def _build_bien_ban():
	# BM24 — Biên bản khai giảng/bế giảng
	_make_doctype({
		"name": "VTTB Bien Ban Lop",
		"naming_rule": "Expression (old style)", "autoname": "BBL-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "loai", "label": "Loại biên bản", "fieldtype": "Select",
			 "options": "Khai giảng\nBế giảng", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ngay", "label": "Ngày", "fieldtype": "Date", "in_list_view": 1},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "co_dai_bieu_ngoai", "label": "Có đại biểu ngoài Viện", "fieldtype": "Check"},
			{"fieldname": "sec1", "label": "Nội dung", "fieldtype": "Section Break"},
			{"fieldname": "noi_dung", "label": "Diễn biến", "fieldtype": "Text Editor"},
			{"fieldname": "thanh_phan", "label": "Thành phần tham dự", "fieldtype": "Small Text"},
			{"fieldname": "file_dinh_kem", "label": "File đính kèm", "fieldtype": "Attach"},
		],
		"permissions": _std_perms(["VTTB Chu Nhiem Lop", "VTTB TTDT Manager"]),
	})


def _build_nhat_ky():
	# Nhật ký lớp + 8 kịch bản sự cố (QT35)
	_make_doctype({
		"name": "VTTB Nhat Ky Su Co",
		"naming_rule": "Expression (old style)", "autoname": "NKSC-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ngay", "label": "Ngày", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
			{"fieldname": "la_su_co", "label": "Là sự cố", "fieldtype": "Check", "in_list_view": 1},
			{"fieldname": "loai_su_co", "label": "Loại sự cố (8 kịch bản)", "fieldtype": "Select",
			 "options": "\n" + SU_CO_8, "depends_on": "eval:doc.la_su_co", "in_list_view": 1},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "muc_do", "label": "Mức độ", "fieldtype": "Select",
			 "options": "Thấp\nTrung bình\nCao\nNghiêm trọng", "depends_on": "eval:doc.la_su_co"},
			{"fieldname": "bao_cao_vt", "label": "Đã báo VT (24 giờ)", "fieldtype": "Check",
			 "depends_on": "eval:doc.muc_do=='Nghiêm trọng'"},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select",
			 "options": "Mở\nĐang xử lý\nĐã đóng", "default": "Mở", "depends_on": "eval:doc.la_su_co"},
			{"fieldname": "sec1", "label": "Nội dung", "fieldtype": "Section Break"},
			{"fieldname": "mo_ta", "label": "Mô tả/diễn biến buổi học", "fieldtype": "Small Text", "reqd": 1},
			{"fieldname": "bien_phap", "label": "Biện pháp xử lý", "fieldtype": "Small Text",
			 "depends_on": "eval:doc.la_su_co"},
		],
		"permissions": _std_perms(["VTTB Chu Nhiem Lop", "VTTB TTDT Manager", "VTTB QLKH Manager"]),
	})


def _bridge_education():
	# FR-10 nền: custom field cầu nối trên DocType của Education
	create_custom_fields({
		"Course Schedule": [
			{"fieldname": "vttb_khoa_dao_tao", "label": "Khóa đào tạo (VTTB)", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "insert_after": "student_group"},
			{"fieldname": "vttb_can_bo_ky_thuat", "label": "Cán bộ kỹ thuật trực (buổi TH)",
			 "fieldtype": "Link", "options": "User", "insert_after": "vttb_khoa_dao_tao"},
		],
		"Student Attendance": [
			{"fieldname": "vttb_so_tiet", "label": "Số tiết (VTTB)", "fieldtype": "Int", "insert_after": "status"},
			{"fieldname": "vttb_hinh_thuc", "label": "Hình thức (VTTB)", "fieldtype": "Select",
			 "options": "Trực tiếp\nTrực tuyến", "insert_after": "vttb_so_tiet"},
			{"fieldname": "vttb_hoc_bu", "label": "Học bù (VTTB)", "fieldtype": "Check",
			 "insert_after": "vttb_hinh_thuc"},
		],
	})


def run():
	_build_bien_ban()
	_build_nhat_ky()
	_bridge_education()
	frappe.db.commit()
	for dt in ["VTTB Bien Ban Lop", "VTTB Nhat Ky Su Co"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
	for cf in ["Course Schedule-vttb_khoa_dao_tao", "Student Attendance-vttb_so_tiet"]:
		print("CUSTOM FIELD", cf, "=>", bool(frappe.db.exists("Custom Field", cf)))
