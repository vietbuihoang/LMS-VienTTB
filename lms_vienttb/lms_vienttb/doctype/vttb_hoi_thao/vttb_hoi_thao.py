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

	def on_submit(self):
		"""FR-13/QT32: bế mạc → sinh GCN (sổ cấp loại C3, nguồn Hội thảo) cho đại biểu
		CÓ MẶT (đối chiếu điểm danh vào-ra, chặn người vắng); số tiết đã áp trần 4/8."""
		for r in self.dai_bieu:
			if not r.co_mat:
				continue
			frappe.get_doc({
				"doctype": "VTTB So Cap", "loai": "C3", "nguon": "Hội thảo",
				"ho_ten": r.ho_ten, "don_vi": r.don_vi, "hoi_thao": self.name,
				"ten_khoa": self.ten_su_kien, "so_tiet": r.so_tiet, "gio_tin_chi": r.so_tiet,
				"ngay_duyet_bm28": self.den_ngay or frappe.utils.nowdate(), "trang_thai": "Chờ phát",
			}).insert(ignore_permissions=True)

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
