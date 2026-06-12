# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document

# Trần tiết quy đổi hội thảo (khoản 2 Điều 6 TT 22/2013; Điều 4 TT 32/2023)
TRAN_TIET = {"Tham dự": 4, "Chủ trì": 8, "Báo cáo": 8}


class VTTBHoiThao(Document):
	def validate(self):
		self.validate_tran_tiet()

	def validate_tran_tiet(self):
		"""Khống chế trần số tiết quy đổi: tham dự ≤ 4, chủ trì/báo cáo ≤ 8."""
		for r in self.dai_bieu:
			tran = TRAN_TIET.get(r.vai_tro)
			if tran and (r.so_tiet or 0) > tran:
				frappe.throw(
					_("Đại biểu {0} ({1}) vượt trần {2} tiết quy đổi.").format(
						r.ho_ten or "?", r.vai_tro, tran
					)
				)
