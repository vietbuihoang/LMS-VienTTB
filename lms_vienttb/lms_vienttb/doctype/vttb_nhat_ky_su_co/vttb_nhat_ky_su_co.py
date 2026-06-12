# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBNhatKySuCo(Document):
	def validate(self):
		self.validate_dong_su_co()

	def validate_dong_su_co(self):
		"""QT35: chỉ đóng sự cố khi đã ghi biện pháp xử lý (theo dõi khắc phục đến khi đóng)."""
		if self.la_su_co and self.trang_thai == "Đã đóng" and not (self.bien_phap or "").strip():
			frappe.throw(_("Không thể đóng sự cố khi chưa ghi biện pháp xử lý."))
