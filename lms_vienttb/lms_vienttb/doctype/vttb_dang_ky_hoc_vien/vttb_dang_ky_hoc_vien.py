# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.model.naming import make_autoname


class VTTBDangKyHocVien(Document):
	def autoname(self):
		"""Cấp mã học viên tự động (FR-05/QT07)."""
		if not self.ma_hv:
			self.ma_hv = make_autoname("HV-.#####")
		self.name = self.ma_hv

	def before_insert(self):
		self.validate_consent()

	def validate_consent(self):
		"""Chặn cứng DLCN: không cho lưu đăng ký nếu chưa có bản đồng ý BM40 hợp lệ
		(Phần 7 Điều 3; QT07). Kênh giấy: cán bộ tạo bản ghi VTTB Dong Y DLCN + scan."""
		if not self.dong_y_dlcn:
			frappe.throw(
				_("Chưa có bản đồng ý xử lý dữ liệu cá nhân (BM40) — không thể lưu đăng ký học viên.")
			)
