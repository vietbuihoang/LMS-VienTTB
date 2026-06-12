# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa


class TestVTTBHoSoLop(FrappeTestCase):
	def _hsl(self, khoa, checklist):
		return frappe.get_doc({
			"doctype": "VTTB Ho So Lop", "khoa_dao_tao": khoa, "trang_thai": "Mở",
			"checklist": checklist,
		})

	def test_khep_chan_khi_thieu_muc_bat_buoc(self):
		"""Không cho khép/nộp lưu khi còn đầu mục bắt buộc chưa có (QT23/BM38)."""
		khoa = _make_khoa("K-HSL-1")
		hsl = self._hsl(khoa.name, [
			{"stt": 1, "ten_muc": "BM18 Danh sách lớp", "bat_buoc": 1, "co": 1},
			{"stt": 2, "ten_muc": "BM23 Điểm danh", "bat_buoc": 1, "co": 0},
		])
		hsl.insert(ignore_permissions=True)
		with self.assertRaises(frappe.ValidationError):
			hsl.submit()

	def test_khep_ok_khi_du_muc_bat_buoc(self):
		khoa = _make_khoa("K-HSL-2")
		hsl = self._hsl(khoa.name, [
			{"stt": 1, "ten_muc": "BM18 Danh sách lớp", "bat_buoc": 1, "co": 1},
			{"stt": 2, "ten_muc": "BM23 Điểm danh", "bat_buoc": 1, "co": 1},
			{"stt": 3, "ten_muc": "Tài liệu khác", "bat_buoc": 0, "co": 0},
		])
		hsl.insert(ignore_permissions=True)
		hsl.submit()
		self.assertEqual(hsl.docstatus, 1)
