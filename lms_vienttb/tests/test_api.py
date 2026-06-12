# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.api import xac_thuc_chung_chi


class TestXacThucChungChi(FrappeTestCase):
	def _sc(self, ho_ten, trang_thai):
		return frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1", "ho_ten": ho_ten,
		                       "don_vi": "BV X", "ten_khoa": "Khoa Y", "nam": 2050,
		                       "trang_thai": trang_thai}).insert(ignore_permissions=True)

	def test_chung_chi_hop_le_tra_4_truong(self):
		sc = self._sc("HV Xac Thuc", "Đã phát")
		res = xac_thuc_chung_chi(sc.so_hieu)
		self.assertTrue(res["found"])
		self.assertEqual(res["ho_ten"], "HV Xac Thuc")
		self.assertEqual(res["hieu_luc"], "Còn hiệu lực")
		# chỉ 4 trường công khai + trạng thái (lọc DLCN — không lộ ngày sinh, CCCD)
		self.assertEqual(set(res.keys()), {"found", "ho_ten", "don_vi", "ten_khoa", "so_hieu", "hieu_luc"})

	def test_chung_chi_thu_hoi_tra_da_thu_hoi(self):
		sc = self._sc("HV Thu Hoi", "Đã thu hồi")
		res = xac_thuc_chung_chi(sc.so_hieu)
		self.assertEqual(res["hieu_luc"], "Đã thu hồi")

	def test_so_hieu_khong_ton_tai(self):
		res = xac_thuc_chung_chi("9999/9999/XXXX-CC")
		self.assertFalse(res["found"])
