# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBBaoCaoNam(FrappeTestCase):
	def test_tong_hop_dem_so_cap_theo_nam(self):
		"""BM45 tự tổng hợp: đếm đúng số văn bản đã cấp trong năm theo loại."""
		for i in range(2):
			frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1",
			                "ho_ten": f"HV BC {i}", "nam": 2035}).insert(ignore_permissions=True)
		frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C4",
		                "ho_ten": "HV BC C4", "nam": 2035}).insert(ignore_permissions=True)
		bc = frappe.get_doc({"doctype": "VTTB Bao Cao Nam", "nam": 2035})
		bc.tong_hop()
		self.assertEqual(bc.tong_cc, 3)
		self.assertEqual(bc.tong_c1, 2)
		self.assertEqual(bc.tong_c4, 1)
