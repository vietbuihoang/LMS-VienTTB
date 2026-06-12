# Copyright (c) 2026, NIMEC and contributors
# FR-06/QT10: sinh Sales Invoice (ERPNext) cho học phí — dịch vụ đào tạo KCT.
# Production cần cấu hình ERPNext: Company của Viện + Item "Phí đào tạo" (thuế KCT).

import frappe
from lms_vienttb.config_params import COMPANY, ITEM_PHI_DAO_TAO


def get_company():
	return (COMPANY or frappe.defaults.get_global_default("company")
	        or frappe.db.get_value("Company", {"is_group": 0}, "name"))


def ensure_item():
	if not frappe.db.exists("Item", ITEM_PHI_DAO_TAO):
		frappe.get_doc({
			"doctype": "Item", "item_code": ITEM_PHI_DAO_TAO, "item_name": ITEM_PHI_DAO_TAO,
			"item_group": frappe.db.get_value("Item Group", {"is_group": 0}, "name"),
			"stock_uom": "Nos", "is_stock_item": 0, "is_sales_item": 1,
			"description": "Phí đào tạo (không chịu thuế GTGT - KCT)",
		}).insert(ignore_permissions=True)
	return ITEM_PHI_DAO_TAO


def ensure_customer(ho_ten):
	existing = frappe.db.get_value("Customer", {"customer_name": ho_ten}, "name")
	if existing:
		return existing
	return frappe.get_doc({
		"doctype": "Customer", "customer_name": ho_ten,
		"customer_group": frappe.db.get_value("Customer Group", {"is_group": 0}, "name"),
		"territory": frappe.db.get_value("Territory", {"is_group": 0}, "name"),
	}).insert(ignore_permissions=True).name


@frappe.whitelist()
def tao_hoa_don_dao_tao(dang_ky):
	"""Sinh Sales Invoice học phí cho 1 đăng ký (mỗi học viên 1 hóa đơn). Idempotent."""
	dk = frappe.get_doc("VTTB Dang Ky Hoc Vien", dang_ky)
	if dk.sales_invoice and frappe.db.exists("Sales Invoice", dk.sales_invoice):
		return dk.sales_invoice
	company = get_company()
	muc_thu = frappe.db.get_value("VTTB Khoa Dao Tao", dk.khoa_dao_tao, "muc_thu") or 0
	ten_khoa = frappe.db.get_value("VTTB Khoa Dao Tao", dk.khoa_dao_tao, "ten_khoa") or dk.khoa_dao_tao
	si = frappe.get_doc({
		"doctype": "Sales Invoice", "company": company,
		"customer": ensure_customer(dk.ho_ten),
		"vttb_khoa_dao_tao": dk.khoa_dao_tao,
		"items": [{
			"item_code": ensure_item(), "qty": 1, "rate": muc_thu,
			"description": "Phí đào tạo khóa {0}".format(ten_khoa),
			"income_account": frappe.db.get_value("Company", company, "default_income_account"),
			"cost_center": frappe.db.get_value("Company", company, "cost_center"),
		}],
	})
	si.insert(ignore_permissions=True)
	dk.db_set("sales_invoice", si.name)
	return si.name
