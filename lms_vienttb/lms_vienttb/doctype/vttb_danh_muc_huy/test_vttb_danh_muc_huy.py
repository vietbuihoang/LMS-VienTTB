# Copyright (c) 2026, NIMEC and contributors
import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBDanhMucHuy(FrappeTestCase):
	def test_chan_ho_so_vinh_vien(self):
		"""QT24: cấm tuyệt đối đưa hồ sơ lưu vĩnh viễn (sổ cấp) vào danh mục hủy."""
		d = frappe.get_doc({"doctype": "VTTB Danh Muc Huy", "nam": 2060,
			"danh_muc": [{"ho_so": "Sổ cấp 2050", "nhom": "Sổ cấp", "thoi_han": "Vĩnh viễn"}]})
		with self.assertRaises(frappe.ValidationError):
			d.insert(ignore_permissions=True)

	def test_ok_ho_so_het_han(self):
		d = frappe.get_doc({"doctype": "VTTB Danh Muc Huy", "nam": 2061,
			"danh_muc": [{"ho_so": "Tập huấn 2055", "nhom": "Tập huấn", "thoi_han": "5 năm"}]})
		d.insert(ignore_permissions=True)
		self.assertEqual(d.nam, 2061)
