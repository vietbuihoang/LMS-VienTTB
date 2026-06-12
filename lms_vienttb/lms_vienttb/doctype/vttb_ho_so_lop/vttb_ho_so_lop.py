# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBHoSoLop(Document):
	def before_submit(self):
		self.validate_du_ho_so()

	def validate_du_ho_so(self):
		"""QT23/BM38: chỉ khép/nộp lưu khi đủ các đầu mục hồ sơ bắt buộc."""
		thieu = [r.ten_muc for r in self.checklist if r.bat_buoc and not r.co]
		if thieu:
			frappe.throw(
				_("Hồ sơ chưa đầy đủ — thiếu đầu mục bắt buộc: {0}. Không thể khép/nộp lưu.").format(
					", ".join(thieu)
				)
			)
