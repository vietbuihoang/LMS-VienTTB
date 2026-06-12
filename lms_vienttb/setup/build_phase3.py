# Copyright (c) 2026, NIMEC and contributors
# Phase 3: tài chính — Hoàn phí (BM21/22, WF-06), Quyết toán khóa (BM35), HĐĐT Log,
# custom field cầu nối Sales Invoice (ERPNext).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase3.run

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms
from lms_vienttb.setup.build_phase1d import _make_workflow


def _build_hoan_phi():
	# BM21 (đề nghị) + BM22 (biên bản xử lý) trên cùng hồ sơ
	_make_doctype({
		"name": "VTTB De Nghi Hoan Phi",
		"naming_rule": "Expression (old style)", "autoname": "HP-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "sec1", "label": "Đề nghị (BM21)", "fieldtype": "Section Break"},
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "dang_ky", "label": "Học viên (đăng ký)", "fieldtype": "Link",
			 "options": "VTTB Dang Ky Hoc Vien", "in_list_view": 1},
			{"fieldname": "ly_do", "label": "Lý do", "fieldtype": "Small Text", "reqd": 1},
			{"fieldname": "nguyen_vong", "label": "Nguyện vọng", "fieldtype": "Select",
			 "options": "Hoàn phí\nChuyển khóa\nBảo lưu", "reqd": 1, "in_list_view": 1},
			{"fieldname": "tai_khoan_nhan", "label": "Tài khoản nhận hoàn", "fieldtype": "Data"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "truoc_khai_giang", "label": "Trước khai giảng ≥ 3 NLV", "fieldtype": "Check"},
			{"fieldname": "phan_tram_thoi_luong", "label": "% thời lượng đã học", "fieldtype": "Percent"},
			{"fieldname": "so_tien_da_nop", "label": "Số tiền đã nộp", "fieldtype": "Currency"},
			{"fieldname": "sec2", "label": "Xử lý (BM22) — tự tính theo khung QT12", "fieldtype": "Section Break"},
			{"fieldname": "muc_hoan_phan_tram", "label": "Mức hoàn (%)", "fieldtype": "Percent", "read_only": 1},
			{"fieldname": "so_tien_hoan", "label": "Số tiền hoàn", "fieldtype": "Currency", "read_only": 1},
			{"fieldname": "col2", "fieldtype": "Column Break"},
			{"fieldname": "ck_tien", "label": "Đã chi hoàn (Tiền)", "fieldtype": "Check"},
			{"fieldname": "ck_hoa_don", "label": "Đã điều chỉnh hóa đơn", "fieldtype": "Check"},
			{"fieldname": "ck_so_ke_toan", "label": "Đã hạch toán giảm doanh thu", "fieldtype": "Check"},
		],
		"permissions": _std_perms(["VTTB TCKT Ke Toan", "VTTB TCKT KTT", "VTTB TTDT Manager",
		                           "VTTB Vien Truong"]),
	})


def _build_quyet_toan():
	# BM35 — Quyết toán khóa học
	_make_doctype({
		"name": "VTTB Quyet Toan Khoa",
		"naming_rule": "Expression (old style)", "autoname": "QTK-.#####",
		"track_changes": 1, "is_submittable": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa đào tạo", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "tong_doanh_thu", "label": "Tổng doanh thu", "fieldtype": "Currency", "in_list_view": 1},
			{"fieldname": "tong_chi", "label": "Tổng chi", "fieldtype": "Currency", "in_list_view": 1},
			{"fieldname": "chenh_lech", "label": "Chênh lệch thu - chi", "fieldtype": "Currency", "read_only": 1},
			{"fieldname": "sec1", "label": "Checklist quyết toán", "fieldtype": "Section Break"},
			{"fieldname": "ck_hoa_don_du", "label": "100% khoản thu có hóa đơn", "fieldtype": "Check"},
			{"fieldname": "ck_hoan_ung", "label": "Hoàn ứng đủ", "fieldtype": "Check"},
			{"fieldname": "ck_khong_chi_ngoai", "label": "Không chi ngoài dự toán chưa duyệt", "fieldtype": "Check"},
			{"fieldname": "ghi_chu", "label": "Giải trình lệch dự toán", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB TCKT Ke Toan", "VTTB TCKT KTT", "VTTB Vien Truong"]),
	})


def _build_hddt_log():
	# Nhật ký giao dịch API hóa đơn điện tử (FR-07) — gated OI-04 (mock trước, sandbox sau)
	_make_doctype({
		"name": "VTTB HDDT Log",
		"naming_rule": "Expression (old style)", "autoname": "HDDT-.######",
		"fields": [
			{"fieldname": "sales_invoice", "label": "Sales Invoice", "fieldtype": "Link",
			 "options": "Sales Invoice", "in_list_view": 1},
			{"fieldname": "thao_tac", "label": "Thao tác", "fieldtype": "Select",
			 "options": "Phát hành\nĐiều chỉnh\nThay thế", "in_list_view": 1},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select",
			 "options": "Đang gửi\nThành công\nLỗi\nChờ retry", "default": "Đang gửi", "in_list_view": 1},
			{"fieldname": "so_hoa_don", "label": "Số hóa đơn", "fieldtype": "Data"},
			{"fieldname": "ma_cqt", "label": "Mã CQT", "fieldtype": "Data"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "request", "label": "Request", "fieldtype": "Code"},
			{"fieldname": "response", "label": "Response", "fieldtype": "Code"},
			{"fieldname": "so_lan_retry", "label": "Số lần retry", "fieldtype": "Int"},
		],
		"permissions": _std_perms(["VTTB TCKT Ke Toan", "VTTB TCKT KTT"]),
	})


def _bridge_sales_invoice():
	create_custom_fields({
		"Sales Invoice": [
			{"fieldname": "vttb_khoa_dao_tao", "label": "Khóa đào tạo (VTTB)", "fieldtype": "Link",
			 "options": "VTTB Khoa Dao Tao", "insert_after": "customer"},
			{"fieldname": "vttb_hddt_so_hoa_don", "label": "Số HĐĐT (VTTB)", "fieldtype": "Data",
			 "insert_after": "vttb_khoa_dao_tao", "read_only": 1},
			{"fieldname": "vttb_hddt_trang_thai", "label": "Trạng thái HĐĐT (VTTB)", "fieldtype": "Select",
			 "options": "\nChưa phát hành\nĐã phát hành\nĐã điều chỉnh\nLỗi", "insert_after": "vttb_hddt_so_hoa_don"},
		],
	})


def _wf06():
	return _make_workflow("WF-06 Hoan Phi", "VTTB De Nghi Hoan Phi", [
		{"state": "Tiếp nhận", "doc_status": "0", "allow_edit": "VTTB TCKT Ke Toan", "style": "Warning"},
		{"state": "TTĐT xác nhận tiến độ", "doc_status": "0", "allow_edit": "VTTB TTDT Manager"},
		{"state": "TCKT lập phương án", "doc_status": "0", "allow_edit": "VTTB TCKT Ke Toan"},
		{"state": "KTT kiểm soát", "doc_status": "0", "allow_edit": "VTTB TCKT KTT"},
		{"state": "VT duyệt", "doc_status": "0", "allow_edit": "VTTB Vien Truong", "style": "Info"},
		{"state": "Đã chi hoàn", "doc_status": "1", "allow_edit": "VTTB TCKT Ke Toan", "style": "Success"},
	], [
		{"state": "Tiếp nhận", "action": "Xác nhận tiến độ", "next_state": "TTĐT xác nhận tiến độ", "allowed": "VTTB TCKT Ke Toan"},
		{"state": "TTĐT xác nhận tiến độ", "action": "Lập phương án", "next_state": "TCKT lập phương án", "allowed": "VTTB TTDT Manager"},
		{"state": "TCKT lập phương án", "action": "Trình KTT", "next_state": "KTT kiểm soát", "allowed": "VTTB TCKT Ke Toan"},
		{"state": "KTT kiểm soát", "action": "Trình VT", "next_state": "VT duyệt", "allowed": "VTTB TCKT KTT"},
		{"state": "VT duyệt", "action": "Duyệt chi hoàn", "next_state": "Đã chi hoàn", "allowed": "VTTB Vien Truong"},
	])


def run():
	_build_hoan_phi()
	_build_quyet_toan()
	_build_hddt_log()
	_bridge_sales_invoice()
	print("WF-06:", _wf06())
	frappe.db.commit()
	for dt in ["VTTB De Nghi Hoan Phi", "VTTB Quyet Toan Khoa", "VTTB HDDT Log"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
	print("CF Sales Invoice vttb_khoa_dao_tao =>", bool(frappe.db.exists("Custom Field", "Sales Invoice-vttb_khoa_dao_tao")))
