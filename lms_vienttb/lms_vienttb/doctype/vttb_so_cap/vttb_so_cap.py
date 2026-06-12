# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from lms_vienttb.config_params import get_ma_dtlt


class VTTBSoCap(Document):
	def autoname(self):
		"""Số hiệu [STT]/[Năm]/[Mã ĐTLT]-CC|GCN (FR-12/QT18). Mã ĐTLT tạm — OI-01."""
		if not self.nam:
			base = self.ngay_duyet_bm28 or frappe.utils.nowdate()
			self.nam = frappe.utils.getdate(base).year
		if not self.so_hieu:
			self.so_vao_so = frappe.db.count("VTTB So Cap", {"nam": self.nam}) + 1
			suffix = "CC" if self.loai == "C1" else "GCN"
			self.so_hieu = "{0}/{1}/{2}-{3}".format(self.so_vao_so, self.nam, get_ma_dtlt(), suffix)
		self.name = self.so_hieu

	def on_trash(self):
		"""Sổ cấp lưu vĩnh viễn — cấm xóa ở mọi cấp quyền (QT19, Luật Lưu trữ)."""
		frappe.throw(_("Sổ cấp chứng chỉ lưu vĩnh viễn — không được xóa bản ghi (QT19)."))
