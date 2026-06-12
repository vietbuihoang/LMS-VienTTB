# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBSoCap(FrappeTestCase):
	def _so_cap(self, ho_ten, nam, loai="C1"):
		return frappe.get_doc({
			"doctype": "VTTB So Cap", "loai": loai, "ho_ten": ho_ten, "nam": nam,
		}).insert(ignore_permissions=True)

	def test_so_hieu_tu_cap(self):
		"""Số hiệu tự sinh [STT]/[Năm]/[Mã ĐTLT]-CC (FR-12)."""
		sc = self._so_cap("Nguyen Van A", 2027)
		self.assertIn("/2027/", sc.so_hieu)
		self.assertTrue(sc.so_hieu.endswith("-CC"))
		self.assertTrue(sc.so_vao_so >= 1)

	def test_khong_duoc_xoa_so_cap(self):
		"""Sổ cấp lưu vĩnh viễn — cấm xóa ở mọi cấp quyền (QT19)."""
		sc = self._so_cap("Nguyen Van B", 2028)
		with self.assertRaises(frappe.ValidationError):
			frappe.delete_doc("VTTB So Cap", sc.name, force=1)
