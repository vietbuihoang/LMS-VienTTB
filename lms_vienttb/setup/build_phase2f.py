# Copyright (c) 2026, NIMEC and contributors
# Phase 2f: Web Form đăng ký học viên công khai (BM14) + ô đồng ý DLCN inline.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase2f.run

import frappe


def _add_consent_fields():
	"""Thêm ô đồng ý DLCN inline lên VTTB Dang Ky Hoc Vien (để Web Form công khai thu thập)."""
	dt = frappe.get_doc("DocType", "VTTB Dang Ky Hoc Vien")
	existing = {f.fieldname for f in dt.fields}
	new_fields = [
		{"fieldname": "xac_nhan_dong_y", "label": "Tôi đã đọc Thông báo xử lý DLCN (BM41) và đồng ý",
		 "fieldtype": "Check"},
		{"fieldname": "dy_cong_khai_cc", "label": "Đồng ý công khai 4 trường khi cấp chứng chỉ",
		 "fieldtype": "Check"},
		{"fieldname": "dy_khao_sat", "label": "Đồng ý nhận khảo sát sau khóa", "fieldtype": "Check"},
		{"fieldname": "dy_thong_tin_moi", "label": "Đồng ý nhận thông tin khóa mới", "fieldtype": "Check"},
	]
	added = []
	for nf in new_fields:
		if nf["fieldname"] in existing:
			continue
		f = dt.append("fields", nf)
		added.append(f)
	if added:
		for i, f in enumerate(dt.fields):
			f.idx = i + 1
		dt.save(ignore_permissions=True)
	return [f.fieldname for f in added]


def _make_web_form():
	name = "dang-ky-hoc-vien"
	if frappe.db.exists("Web Form", name):
		frappe.delete_doc("Web Form", name, force=1)
	frappe.get_doc({
		"doctype": "Web Form",
		"name": name,
		"title": "Đăng ký học viên",
		"route": "dang-ky-hoc-vien",
		"doc_type": "VTTB Dang Ky Hoc Vien",
		"module": "LMS VienTTB",
		"is_standard": 1,
		"published": 1,
		"login_required": 0,
		"allow_multiple": 1,
		"allow_edit": 0,
		"anonymous": 1,
		"show_attachments": 0,
		"introduction_text": "Phiếu đăng ký tham dự khóa đào tạo của Viện Trang thiết bị và Công trình y tế. "
		                     "Vui lòng đọc Thông báo xử lý dữ liệu cá nhân (BM41) và tích ô đồng ý ở cuối phiếu.",
		"success_message": "Đã tiếp nhận đăng ký. Viện sẽ liên hệ xác nhận và hướng dẫn nộp phí.",
		"web_form_fields": [
			{"fieldname": "khoa_dao_tao", "fieldtype": "Link", "options": "VTTB Khoa Dao Tao",
			 "label": "Khóa đào tạo", "reqd": 1},
			{"fieldname": "ho_ten", "fieldtype": "Data", "label": "Họ tên", "reqd": 1},
			{"fieldname": "ngay_sinh", "fieldtype": "Date", "label": "Ngày sinh"},
			{"fieldname": "gioi_tinh", "fieldtype": "Select", "options": "Nam\nNữ\nKhác", "label": "Giới tính"},
			{"fieldname": "cccd", "fieldtype": "Data", "label": "CCCD"},
			{"fieldname": "don_vi", "fieldtype": "Data", "label": "Đơn vị công tác"},
			{"fieldname": "khoa_phong_chuc_danh", "fieldtype": "Data", "label": "Khoa/phòng – chức danh"},
			{"fieldname": "trinh_do", "fieldtype": "Data", "label": "Trình độ"},
			{"fieldname": "so_gphn", "fieldtype": "Data", "label": "Số GPHN (nếu có)"},
			{"fieldname": "sdt", "fieldtype": "Data", "label": "Số điện thoại", "reqd": 1},
			{"fieldname": "email", "fieldtype": "Data", "label": "Email", "reqd": 1},
			{"fieldname": "thong_tin_hoa_don", "fieldtype": "Small Text", "label": "Thông tin xuất hóa đơn"},
			{"fieldname": "xac_nhan_dong_y", "fieldtype": "Check",
			 "label": "Tôi đã đọc Thông báo xử lý DLCN (BM41) và đồng ý", "reqd": 1},
			{"fieldname": "dy_cong_khai_cc", "fieldtype": "Check", "label": "Đồng ý công khai khi cấp chứng chỉ"},
			{"fieldname": "dy_khao_sat", "fieldtype": "Check", "label": "Đồng ý nhận khảo sát sau khóa"},
			{"fieldname": "dy_thong_tin_moi", "fieldtype": "Check", "label": "Đồng ý nhận thông tin khóa mới"},
		],
	}).insert(ignore_permissions=True)
	return name


def run():
	print("Added consent fields:", _add_consent_fields())
	print("Web Form:", _make_web_form())
	frappe.db.commit()
