# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBCapLaiDieuChinh(Document):
	def validate(self):
		self.validate_so_cap_goc()

	def validate_so_cap_goc(self):
		"""QT20: chỉ cấp lại/điều chỉnh trên chứng chỉ còn hiệu lực; chặn chứng chỉ đã thu hồi
		(chống hợp pháp hóa chứng chỉ giả)."""
		trang_thai = frappe.db.get_value("VTTB So Cap", self.so_cap_goc, "trang_thai")
		if trang_thai == "Đã thu hồi":
			frappe.throw(_("Chứng chỉ {0} đã bị thu hồi — không thể cấp lại/điều chỉnh.").format(self.so_cap_goc))
