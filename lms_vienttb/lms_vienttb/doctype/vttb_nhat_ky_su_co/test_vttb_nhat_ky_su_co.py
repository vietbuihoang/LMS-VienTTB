# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa


class TestVTTBNhatKySuCo(FrappeTestCase):
	def _su_co(self, khoa, trang_thai, bien_phap=None):
		return frappe.get_doc({
			"doctype": "VTTB Nhat Ky Su Co", "khoa_dao_tao": khoa, "ngay": "2026-09-05",
			"la_su_co": 1, "loai_su_co": "Hủy lớp", "muc_do": "Cao",
			"trang_thai": trang_thai, "mo_ta": "Sự cố thử nghiệm", "bien_phap": bien_phap,
		})

	def test_cannot_close_without_bien_phap(self):
		"""Không cho đóng sự cố khi chưa ghi biện pháp xử lý (QT35 theo dõi đến khi đóng)."""
		khoa = _make_khoa("K-SC-1")
		with self.assertRaises(frappe.ValidationError):
			self._su_co(khoa.name, "Đã đóng").insert(ignore_permissions=True)

	def test_can_close_with_bien_phap(self):
		"""Đóng sự cố được khi đã ghi biện pháp."""
		khoa = _make_khoa("K-SC-2")
		sc = self._su_co(khoa.name, "Đã đóng", bien_phap="Đã hoàn phí 100% và thông báo học viên")
		sc.insert(ignore_permissions=True)
		self.assertEqual(sc.trang_thai, "Đã đóng")
