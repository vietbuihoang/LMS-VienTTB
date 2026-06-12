# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class VTTBQuyetToanKhoa(Document):
	def validate(self):
		self.chenh_lech = (self.tong_doanh_thu or 0) - (self.tong_chi or 0)

	@frappe.whitelist()
	def tong_hop(self):
		"""FR-21/QT33: tự tổng hợp doanh thu từ Sales Invoice đã xuất của khóa
		(đối chiếu BM20). Tổng chi nhập tay hoặc từ chứng từ chi gắn dimension khóa."""
		self.tong_doanh_thu = frappe.db.get_value(
			"Sales Invoice", {"vttb_khoa_dao_tao": self.khoa_dao_tao, "docstatus": 1}, "sum(grand_total)"
		) or 0
		self.chenh_lech = (self.tong_doanh_thu or 0) - (self.tong_chi or 0)
		return {"tong_doanh_thu": self.tong_doanh_thu, "chenh_lech": self.chenh_lech}
