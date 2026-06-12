# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBThuHoi(FrappeTestCase):
	def test_thu_hoi_cap_nhat_trang_thai_so_cap(self):
		"""QT20/§8.4: submit thu hồi → cập nhật sổ cấp 'Đã thu hồi'."""
		sc = frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1", "ho_ten": "HV ThuHoi",
		                     "nam": 2040, "trang_thai": "Đã phát"}).insert(ignore_permissions=True)
		th = frappe.get_doc({"doctype": "VTTB Thu Hoi", "so_cap": sc.name, "ly_do": "Gian lận"})
		th.insert(ignore_permissions=True)
		th.submit()
		self.assertEqual(frappe.db.get_value("VTTB So Cap", sc.name, "trang_thai"), "Đã thu hồi")
