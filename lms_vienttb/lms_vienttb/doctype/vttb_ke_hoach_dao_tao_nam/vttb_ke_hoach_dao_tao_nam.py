# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBKeHoachDaoTaoNam(Document):
	def before_submit(self):
		self.validate_danh_muc_khoa()

	def validate_danh_muc_khoa(self):
		"""Tiêu chí hoàn thành QT01: mỗi dòng khóa phải đủ đơn vị phụ trách,
		mức thu dự kiến và quý – địa điểm; thiếu một trong ba thì không cho trình duyệt."""
		for i, row in enumerate(self.danh_muc_khoa, start=1):
			thieu = []
			if not row.don_vi_phu_trach:
				thieu.append("đơn vị phụ trách")
			if not row.muc_thu_du_kien:
				thieu.append("mức thu dự kiến")
			if not row.quy_dia_diem:
				thieu.append("quý – địa điểm")
			if thieu:
				frappe.throw(
					_("Dòng khóa {0} ('{1}') thiếu: {2} — không thể trình duyệt (QT01).").format(
						i, row.ten_khoa or "?", ", ".join(thieu)
					)
				)
