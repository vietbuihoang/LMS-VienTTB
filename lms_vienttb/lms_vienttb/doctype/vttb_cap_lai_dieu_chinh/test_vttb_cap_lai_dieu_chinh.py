# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBCapLaiDieuChinh(FrappeTestCase):
	def _so_cap(self, trang_thai):
		return frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1", "ho_ten": "HV CL",
		                       "nam": 2041, "trang_thai": trang_thai}).insert(ignore_permissions=True)

	def test_khong_cap_lai_chung_chi_da_thu_hoi(self):
		"""Chặn cấp lại chứng chỉ đã thu hồi (chống hợp pháp hóa)."""
		sc = self._so_cap("Đã thu hồi")
		cl = frappe.get_doc({"doctype": "VTTB Cap Lai Dieu Chinh", "so_cap_goc": sc.name,
		                     "loai": "Cấp lại", "ly_do": "Mất bản gốc"})
		with self.assertRaises(frappe.ValidationError):
			cl.insert(ignore_permissions=True)

	def test_cap_lai_chung_chi_hop_le_ok(self):
		sc = self._so_cap("Đã phát")
		cl = frappe.get_doc({"doctype": "VTTB Cap Lai Dieu Chinh", "so_cap_goc": sc.name,
		                     "loai": "Cấp lại", "ly_do": "Mất bản gốc"})
		cl.insert(ignore_permissions=True)
		self.assertEqual(cl.loai, "Cấp lại")
