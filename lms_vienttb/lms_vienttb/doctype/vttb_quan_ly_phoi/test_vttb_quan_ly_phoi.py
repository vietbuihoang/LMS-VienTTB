# Copyright (c) 2026, NIMEC and contributors
import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBQuanLyPhoi(FrappeTestCase):
	def test_ton_phoi(self):
		"""Tồn phôi = nhập - xuất - hủy."""
		d = frappe.get_doc({"doctype": "VTTB Quan Ly Phoi", "nam": 2060, "loai_phoi": "C1",
			"so_nhap": 100, "so_xuat": 30, "so_huy": 5}).insert(ignore_permissions=True)
		self.assertEqual(d.ton, 65)
