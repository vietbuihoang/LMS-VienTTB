# Copyright (c) 2026, NIMEC and contributors
# Phase 4b: FR-15 Hồ sơ lớp (BM36) + FR-14 Khảo sát (BM33) & Khiếu nại + Báo cáo khóa (BM34).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase4b.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms


def _build_ho_so_lop():
	_make_doctype({
		"name": "VTTB Ho So Item",
		"istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "stt", "label": "STT", "fieldtype": "Int", "columns": 1, "in_list_view": 1},
			{"fieldname": "ten_muc", "label": "Đầu mục hồ sơ", "fieldtype": "Data", "reqd": 1,
			 "in_list_view": 1, "columns": 6},
			{"fieldname": "bat_buoc", "label": "Bắt buộc", "fieldtype": "Check", "in_list_view": 1, "columns": 1},
			{"fieldname": "co", "label": "Có", "fieldtype": "Check", "in_list_view": 1, "columns": 1},
			{"fieldname": "ghi_chu", "label": "Ghi chú", "fieldtype": "Data", "columns": 3},
		],
		"permissions": [],
	})
	# BM36 — Danh mục hồ sơ lớp (18 đầu mục)
	_make_doctype({
		"name": "VTTB Ho So Lop",
		"naming_rule": "Expression (old style)", "autoname": "HSL-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ma_ho_so", "label": "Mã hồ sơ", "fieldtype": "Data", "in_list_view": 1},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select",
			 "options": "Mở\nĐã khép\nĐã nộp lưu", "default": "Mở", "in_list_view": 1},
			{"fieldname": "thoi_han_luu", "label": "Thời hạn lưu", "fieldtype": "Select",
			 "options": "5 năm\n10 năm\n20 năm\nVĩnh viễn", "default": "10 năm"},
			{"fieldname": "sec1", "label": "Checklist 18 đầu mục (BM36)", "fieldtype": "Section Break"},
			{"fieldname": "checklist", "label": "Danh mục hồ sơ", "fieldtype": "Table",
			 "options": "VTTB Ho So Item", "reqd": 1},
		],
		"permissions": _std_perms(["VTTB Chu Nhiem Lop", "VTTB QLKH Manager", "VTTB HCTH Van Thu"]),
	})


def _build_khao_sat():
	# BM33 — Phiếu khảo sát học viên (ẩn danh tùy chọn)
	_make_doctype({
		"name": "VTTB Khao Sat Phan Hoi",
		"naming_rule": "Expression (old style)", "autoname": "KS-.######",
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "an_danh", "label": "Ẩn danh", "fieldtype": "Check", "default": 1},
			{"fieldname": "sec1", "label": "9 tiêu chí (thang 5)", "fieldtype": "Section Break"},
			{"fieldname": "tc_noi_dung", "label": "Nội dung", "fieldtype": "Rating"},
			{"fieldname": "tc_tai_lieu", "label": "Tài liệu", "fieldtype": "Rating"},
			{"fieldname": "tc_gv_chuyen_mon", "label": "GV chuyên môn", "fieldtype": "Rating"},
			{"fieldname": "tc_gv_phuong_phap", "label": "GV phương pháp", "fieldtype": "Rating"},
			{"fieldname": "tc_thuc_hanh", "label": "Thực hành", "fieldtype": "Rating"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "tc_to_chuc", "label": "Tổ chức", "fieldtype": "Rating"},
			{"fieldname": "tc_co_so", "label": "Cơ sở vật chất/nền tảng", "fieldtype": "Rating"},
			{"fieldname": "tc_thu_tuc", "label": "Thủ tục phí – hóa đơn", "fieldtype": "Rating"},
			{"fieldname": "tc_ky_vong", "label": "Đáp ứng kỳ vọng", "fieldtype": "Rating"},
			{"fieldname": "sec2", "label": "Ý kiến mở", "fieldtype": "Section Break"},
			{"fieldname": "y_kien", "label": "Ý kiến", "fieldtype": "Small Text"},
			{"fieldname": "dong_y_lien_he", "label": "Đồng ý liên hệ sau khóa", "fieldtype": "Check"},
		],
		"permissions": _std_perms(["VTTB TTDT Manager", "VTTB QLKH Manager"]),
	})


def _build_khieu_nai():
	_make_doctype({
		"name": "VTTB Khieu Nai",
		"naming_rule": "Expression (old style)", "autoname": "KN-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "nguoi_phan_anh", "label": "Người phản ánh", "fieldtype": "Data", "in_list_view": 1},
			{"fieldname": "khoa_dao_tao", "label": "Khóa liên quan", "fieldtype": "Link", "options": "VTTB Khoa Dao Tao"},
			{"fieldname": "phan_loai", "label": "Phân loại", "fieldtype": "Select",
			 "options": "Học thuật\nTài chính\nHành vi\nDLCN", "in_list_view": 1},
			{"fieldname": "kenh", "label": "Kênh tiếp nhận", "fieldtype": "Select",
			 "options": "Trực tiếp\nĐiện thoại\nEmail\nWeb Form\nVăn bản"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "ngay_tiep_nhan", "label": "Ngày tiếp nhận", "fieldtype": "Date"},
			{"fieldname": "han_xu_ly", "label": "Hạn xử lý", "fieldtype": "Date"},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select",
			 "options": "Tiếp nhận\nĐang xác minh\nĐã kết luận\nĐã trả lời", "default": "Tiếp nhận", "in_list_view": 1},
			{"fieldname": "sec1", "label": "Nội dung & xử lý", "fieldtype": "Section Break"},
			{"fieldname": "noi_dung", "label": "Nội dung phản ánh", "fieldtype": "Small Text", "reqd": 1},
			{"fieldname": "ket_luan", "label": "Kết luận + phương án", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB TTDT Manager", "VTTB Vien Truong"]),
	})
	# BM34 — Báo cáo tổng kết khóa
	_make_doctype({
		"name": "VTTB Bao Cao Khoa",
		"naming_rule": "Expression (old style)", "autoname": "BCK-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "so_hv", "label": "Số học viên", "fieldtype": "Int"},
			{"fieldname": "so_cap_cc", "label": "Số được cấp chứng chỉ", "fieldtype": "Int"},
			{"fieldname": "diem_khao_sat_tb", "label": "Điểm khảo sát TB", "fieldtype": "Float"},
			{"fieldname": "sec1", "label": "Đánh giá & cải tiến", "fieldtype": "Section Break"},
			{"fieldname": "danh_gia", "label": "Đánh giá", "fieldtype": "Text Editor"},
			{"fieldname": "cai_tien", "label": "Danh mục cải tiến", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB TTDT Manager", "VTTB QLKH Manager"]),
	})


def run():
	_build_ho_so_lop()
	_build_khao_sat()
	_build_khieu_nai()
	frappe.db.commit()
	for dt in ["VTTB Ho So Lop", "VTTB Ho So Item", "VTTB Khao Sat Phan Hoi", "VTTB Khieu Nai", "VTTB Bao Cao Khoa"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
