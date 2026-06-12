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
		self.dam_bao_consent()

	def dam_bao_consent(self):
		"""Chặn cứng DLCN (Phần 7 Điều 3; QT07): phải có đồng ý BM40 hợp lệ.
		- Web Form công khai: tích ô đồng ý inline → tự sinh bản ghi VTTB Dong Y DLCN.
		- Kênh giấy: cán bộ gắn sẵn dong_y_dlcn (đã nhận bản ký + scan).
		Không có cả hai → chặn lưu."""
		if self.dong_y_dlcn:
			return
		if self.xac_nhan_dong_y:
			consent = frappe.get_doc({
				"doctype": "VTTB Dong Y DLCN", "ho_ten": self.ho_ten, "cccd": self.cccd,
				"email": self.email, "phien_ban_bm41": "1.0", "kenh": "Web Form",
				"md_quan_ly_lop": 1,
				"md_cong_khai_cc": 1 if self.dy_cong_khai_cc else 0,
				"md_khao_sat": 1 if self.dy_khao_sat else 0,
				"md_thong_tin_khoa_moi": 1 if self.dy_thong_tin_moi else 0,
			}).insert(ignore_permissions=True)
			self.dong_y_dlcn = consent.name
			return
		frappe.throw(
			_("Chưa có bản đồng ý xử lý dữ liệu cá nhân (BM40) — không thể lưu đăng ký học viên.")
		)
