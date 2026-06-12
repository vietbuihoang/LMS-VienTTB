# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBGiangVien(FrappeTestCase):
	def _gv(self, ma, trang_thai, minh_chung):
		return frappe.get_doc({
			"doctype": "VTTB Giang Vien",
			"ma_gv": ma,
			"ho_ten": "Test GV " + ma,
			"loai_gv": "Thỉnh giảng",
			"don_vi": "Khoa CN Thiet bi y te",
			"trang_thai": trang_thai,
			"ngay_cap_nhat_ho_so": "2026-06-12",
			"minh_chung": minh_chung,
		})

	def test_dat_chuan_blocked_when_minh_chung_incomplete(self):
		"""Không cho đặt 'Đạt chuẩn' nếu còn mục minh chứng chưa tick (BM11)."""
		gv = self._gv("GV-TEST-DC1", "Đạt chuẩn", [
			{"muc": "Lý lịch khoa học", "co": 1},
			{"muc": "Bản cam kết", "co": 0},
		])
		with self.assertRaises(frappe.ValidationError):
			gv.insert(ignore_permissions=True)

	def test_dat_chuan_ok_when_all_ticked(self):
		"""Đặt 'Đạt chuẩn' thành công khi mọi mục minh chứng đã tick."""
		gv = self._gv("GV-TEST-DC2", "Đạt chuẩn", [
			{"muc": "Lý lịch khoa học", "co": 1},
			{"muc": "Bản cam kết", "co": 1},
		])
		gv.insert(ignore_permissions=True)
		self.assertEqual(gv.trang_thai, "Đạt chuẩn")

	def test_cho_duyet_allows_incomplete(self):
		"""Trạng thái 'Chờ duyệt' không bị ràng buộc minh chứng."""
		gv = self._gv("GV-TEST-CD1", "Chờ duyệt", [
			{"muc": "Lý lịch khoa học", "co": 0},
		])
		gv.insert(ignore_permissions=True)
		self.assertEqual(gv.trang_thai, "Chờ duyệt")
