# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBYeuCauChuThe(Document):
	def validate(self):
		self.validate_can_cu_tu_choi()

	def validate_can_cu_tu_choi(self):
		"""Từ chối yêu cầu chủ thể dữ liệu phải nêu căn cứ (Điều 19 Luật 91/2025)."""
		if self.ket_qua == "Từ chối" and not (self.can_cu_tu_choi or "").strip():
			frappe.throw(_("Từ chối yêu cầu của chủ thể dữ liệu phải nêu căn cứ (Điều 19 Luật 91/2025)."))
