# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBHoiThao(FrappeTestCase):
	def _ht(self, vai_tro, so_tiet):
		return frappe.get_doc({
			"doctype": "VTTB Hoi Thao", "ten_su_kien": "Hoi thao TBYT",
			"dai_bieu": [{"ho_ten": "Nguyen Van A", "vai_tro": vai_tro, "so_tiet": so_tiet}],
		})

	def test_tham_du_vuot_4_tiet_bi_chan(self):
		"""Trần tiết: đại biểu 'Tham dự' tối đa 4 tiết (khoản 2 Điều 6 TT 22/2013)."""
		with self.assertRaises(frappe.ValidationError):
			self._ht("Tham dự", 5).insert(ignore_permissions=True)

	def test_tham_du_4_tiet_ok(self):
		d = self._ht("Tham dự", 4)
		d.insert(ignore_permissions=True)
		self.assertEqual(d.dai_bieu[0].so_tiet, 4)

	def test_bao_cao_vuot_8_tiet_bi_chan(self):
		"""Trần tiết: 'Báo cáo'/'Chủ trì' tối đa 8 tiết."""
		with self.assertRaises(frappe.ValidationError):
			self._ht("Báo cáo", 9).insert(ignore_permissions=True)
