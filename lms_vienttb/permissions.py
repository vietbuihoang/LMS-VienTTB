# Copyright (c) 2026, NIMEC and contributors
# Phân quyền mức bản ghi (row-level) — need-to-know theo BM49 / Phần 7 Điều 6.

import frappe

# Vai trò toàn quyền xem (lãnh đạo + đầu mối quản lý + DPO)
PRIVILEGED = {
	"System Manager",
	"VTTB Vien Truong",
	"VTTB QLKH Manager",
	"VTTB TTDT Manager",
	"VTTB DPO",
}


def khoa_dao_tao_query(user=None):
	"""permission_query_conditions cho VTTB Khoa Dao Tao.
	Chủ nhiệm lớp chỉ thấy khóa mình phụ trách; vai trò quản lý thấy tất cả."""
	if not user:
		user = frappe.session.user
	roles = set(frappe.get_roles(user))
	if roles & PRIVILEGED:
		return ""
	if "VTTB Chu Nhiem Lop" in roles:
		return "`tabVTTB Khoa Dao Tao`.chu_nhiem_lop = {0}".format(frappe.db.escape(user))
	return ""


def khoa_dao_tao_has_permission(doc, user=None, permission_type=None):
	"""has_permission cho thao tác trên từng bản ghi khóa đào tạo."""
	if not user:
		user = frappe.session.user
	roles = set(frappe.get_roles(user))
	if roles & PRIVILEGED:
		return True
	if "VTTB Chu Nhiem Lop" in roles:
		return doc.get("chu_nhiem_lop") == user
	return True
