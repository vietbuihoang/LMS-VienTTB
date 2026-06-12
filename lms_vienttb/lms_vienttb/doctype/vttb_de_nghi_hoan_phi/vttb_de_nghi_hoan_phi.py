# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from lms_vienttb.config_params import tinh_muc_hoan


class VTTBDeNghiHoanPhi(Document):
	def validate(self):
		self.tinh_hoan_phi()

	def tinh_hoan_phi(self):
		"""QT12: tự áp khung hoàn theo tiến độ (trước khai giảng 100%; <30% → 70%; ≥30% → 0%)."""
		self.muc_hoan_phan_tram = tinh_muc_hoan(self.truoc_khai_giang, self.phan_tram_thoi_luong)
		self.so_tien_hoan = (self.so_tien_da_nop or 0) * self.muc_hoan_phan_tram / 100.0

	def before_submit(self):
		self.validate_khep_ho_so()

	def validate_khep_ho_so(self):
		"""Khép hồ sơ (submit) cần đủ 3 cấu phần: Tiền – Hóa đơn – Sổ kế toán (QT12)."""
		if self.nguyen_vong == "Hoàn phí" and self.so_tien_hoan:
			if not (self.ck_tien and self.ck_hoa_don and self.ck_so_ke_toan):
				frappe.throw(_("Chưa đủ 3 cấu phần (Tiền – Hóa đơn – Sổ kế toán) — không thể khép hồ sơ hoàn phí."))
