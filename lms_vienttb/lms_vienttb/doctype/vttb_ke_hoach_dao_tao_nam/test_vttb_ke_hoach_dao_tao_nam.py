# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestVTTBKeHoachDaoTaoNam(FrappeTestCase):
	def _kh(self, nam, row):
		return frappe.get_doc({
			"doctype": "VTTB Ke Hoach Dao Tao Nam",
			"nam": nam, "muc_tieu": "16 khóa, 500 HV",
			"danh_gia_nam_truoc": "<p>Năm trước đạt kế hoạch</p>",
			"danh_muc_khoa": [row],
		})

	def test_submit_blocked_when_row_thieu_thuoc_tinh(self):
		"""Không cho trình duyệt nếu dòng khóa thiếu 1 trong 3: đơn vị/mức thu/quý (FR-01)."""
		kh = self._kh(2031, {
			"ten_khoa": "QL TBYT", "muc_thu_du_kien": 5500000, "quy_dia_diem": "Q3 - Hà Nội",
			# thiếu don_vi_phu_trach
		})
		kh.insert(ignore_permissions=True)  # draft OK
		with self.assertRaises(frappe.ValidationError):
			kh.submit()

	def test_submit_ok_when_row_du_thuoc_tinh(self):
		"""Trình duyệt thành công khi dòng khóa đủ 3 thuộc tính bắt buộc."""
		kh = self._kh(2032, {
			"ten_khoa": "QL TBYT", "muc_thu_du_kien": 5500000, "quy_dia_diem": "Q3 - Hà Nội",
			"don_vi_phu_trach": "Trung tâm Đào tạo",
		})
		kh.insert(ignore_permissions=True)
		kh.submit()
		self.assertEqual(kh.docstatus, 1)
