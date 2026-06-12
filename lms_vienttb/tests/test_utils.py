# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.utils import so_ngay_lam_viec, danh_sach_cc_qua_han


class TestNLV(FrappeTestCase):
	def test_thu_2_den_thu_2_sau_la_5_nlv(self):
		# 2026-06-08 (T2) -> 2026-06-15 (T2): 7 ngày lịch, trừ T7+CN = 5 NLV
		self.assertEqual(so_ngay_lam_viec("2026-06-08", "2026-06-15"), 5)

	def test_thu_6_den_thu_2_la_1_nlv(self):
		# 2026-06-12 (T6) -> 2026-06-15 (T2): bỏ T7, CN -> chỉ T2 = 1 NLV
		self.assertEqual(so_ngay_lam_viec("2026-06-12", "2026-06-15"), 1)

	def test_cung_ngay_la_0(self):
		self.assertEqual(so_ngay_lam_viec("2026-06-12", "2026-06-12"), 0)


class TestDongHoChungChi(FrappeTestCase):
	def test_phat_hien_cc_qua_han_15nlv(self):
		"""Đồng hồ 15 NLV: sổ cấp 'Chờ phát' duyệt từ lâu phải vào danh sách quá hạn."""
		cu = frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1", "ho_ten": "HV Qua Han",
		                     "nam": 2020, "ngay_duyet_bm28": "2020-01-01", "trang_thai": "Chờ phát"})
		cu.insert(ignore_permissions=True)
		moi = frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1", "ho_ten": "HV Moi",
		                      "nam": 2020, "ngay_duyet_bm28": frappe.utils.nowdate(), "trang_thai": "Chờ phát"})
		moi.insert(ignore_permissions=True)
		names = [r.name for r in danh_sach_cc_qua_han()]
		self.assertIn(cu.name, names)
		self.assertNotIn(moi.name, names)
