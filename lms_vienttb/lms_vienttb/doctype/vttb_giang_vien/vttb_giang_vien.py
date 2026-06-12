# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBGiangVien(Document):
	def validate(self):
		self.validate_dat_chuan()

	def validate_dat_chuan(self):
		"""Chỉ cho đặt 'Đạt chuẩn' khi tick đủ checklist minh chứng (BM11, FR-04)."""
		if self.trang_thai == "Đạt chuẩn":
			chua_tick = [m.muc for m in self.minh_chung if not m.co]
			if chua_tick:
				frappe.throw(
					_("Không thể đặt trạng thái 'Đạt chuẩn': còn mục minh chứng chưa tick: {0}").format(
						", ".join(chua_tick)
					)
				)
