# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBYeuCauChuThe(FrappeTestCase):
	def test_tu_choi_thieu_can_cu_bi_chan(self):
		"""Từ chối yêu cầu chủ thể phải nêu căn cứ (Điều 19 Luật 91/2025)."""
		d = frappe.get_doc({
			"doctype": "VTTB Yeu Cau Chu The", "chu_the": "Nguyen Van A",
			"loai_yeu_cau": "Xóa", "ket_qua": "Từ chối",
		})
		with self.assertRaises(frappe.ValidationError):
			d.insert(ignore_permissions=True)

	def test_tu_choi_co_can_cu_ok(self):
		d = frappe.get_doc({
			"doctype": "VTTB Yeu Cau Chu The", "chu_the": "Nguyen Van A",
			"loai_yeu_cau": "Xóa", "ket_qua": "Từ chối",
			"can_cu_tu_choi": "Dữ liệu sổ cấp lưu vĩnh viễn theo Luật Lưu trữ",
		})
		d.insert(ignore_permissions=True)
		self.assertEqual(d.ket_qua, "Từ chối")
