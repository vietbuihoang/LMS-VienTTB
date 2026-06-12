# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa


class TestVTTBDeNghiHoanPhi(FrappeTestCase):
	def _hp(self, khoa, truoc_kg, pct_tl, da_nop=5000000):
		return frappe.get_doc({
			"doctype": "VTTB De Nghi Hoan Phi", "khoa_dao_tao": khoa, "ly_do": "Bận công tác",
			"nguyen_vong": "Hoàn phí", "truoc_khai_giang": truoc_kg,
			"phan_tram_thoi_luong": pct_tl, "so_tien_da_nop": da_nop,
		})

	def test_truoc_khai_giang_hoan_100(self):
		khoa = _make_khoa("K-HP-1")
		hp = self._hp(khoa.name, 1, 0, 5000000)
		hp.insert(ignore_permissions=True)
		self.assertEqual(hp.muc_hoan_phan_tram, 100)
		self.assertEqual(hp.so_tien_hoan, 5000000)

	def test_duoi_30pct_hoan_70(self):
		khoa = _make_khoa("K-HP-2")
		hp = self._hp(khoa.name, 0, 20, 5000000)
		hp.insert(ignore_permissions=True)
		self.assertEqual(hp.muc_hoan_phan_tram, 70)
		self.assertEqual(hp.so_tien_hoan, 3500000)

	def test_tren_30pct_hoan_0(self):
		khoa = _make_khoa("K-HP-3")
		hp = self._hp(khoa.name, 0, 50, 5000000)
		hp.insert(ignore_permissions=True)
		self.assertEqual(hp.muc_hoan_phan_tram, 0)
		self.assertEqual(hp.so_tien_hoan, 0)

	def test_khep_ho_so_thieu_cau_phan_bi_chan(self):
		"""Không cho khép hồ sơ hoàn phí khi chưa đủ 3 cấu phần Tiền–Hóa đơn–Sổ kế toán."""
		khoa = _make_khoa("K-HP-4")
		hp = self._hp(khoa.name, 1, 0, 5000000)  # hoàn 100%
		hp.insert(ignore_permissions=True)
		with self.assertRaises(frappe.ValidationError):
			hp.submit()

	def test_khep_ho_so_du_3_cau_phan_ok(self):
		"""Khép hồ sơ được khi đủ 3 cấu phần."""
		khoa = _make_khoa("K-HP-5")
		hp = self._hp(khoa.name, 1, 0, 5000000)
		hp.ck_tien = 1
		hp.ck_hoa_don = 1
		hp.ck_so_ke_toan = 1
		hp.insert(ignore_permissions=True)
		hp.submit()
		self.assertEqual(hp.docstatus, 1)
