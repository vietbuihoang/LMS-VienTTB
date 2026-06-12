# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa


class TestVTTBXetHoanThanh(FrappeTestCase):
	def _xht(self, khoa, row):
		return frappe.get_doc({
			"doctype": "VTTB Xet Hoan Thanh", "khoa_dao_tao": khoa, "ngay_xet": "2026-09-13",
			"danh_sach": [row],
		})

	def test_blocked_dat_dieu_kien_thieu_dieu_kien(self):
		"""Chặn cứng: kết luận 'Đủ điều kiện cấp' nhưng thiếu 1 trong 4 điều kiện (QT17)."""
		khoa = _make_khoa("K-XHT-1")
		row = {
			"ho_ten": "Nguyen Van A", "dk_thuoc_ds": 1, "dk_tham_du": 1, "dk_dat_kiem_tra": 1,
			"dk_hoan_phi": 0,  # nợ phí
			"ket_luan": "Đủ điều kiện cấp C1",
		}
		with self.assertRaises(frappe.ValidationError):
			self._xht(khoa.name, row).insert(ignore_permissions=True)

	def test_ok_dat_dieu_kien_du_4(self):
		"""Đủ cả 4 điều kiện → kết luận 'Đủ điều kiện cấp' hợp lệ."""
		khoa = _make_khoa("K-XHT-2")
		row = {
			"ho_ten": "Nguyen Van A", "dk_thuoc_ds": 1, "dk_tham_du": 1, "dk_dat_kiem_tra": 1,
			"dk_hoan_phi": 1, "ket_luan": "Đủ điều kiện cấp C1",
		}
		d = self._xht(khoa.name, row)
		d.insert(ignore_permissions=True)
		self.assertEqual(d.danh_sach[0].ket_luan, "Đủ điều kiện cấp C1")

	def test_ok_khong_cap_khong_rang_buoc(self):
		"""Kết luận 'Không cấp' không bị ràng buộc đủ điều kiện."""
		khoa = _make_khoa("K-XHT-3")
		row = {"ho_ten": "Nguyen Van B", "dk_thuoc_ds": 1, "ket_luan": "Không cấp"}
		d = self._xht(khoa.name, row)
		d.insert(ignore_permissions=True)
		self.assertEqual(d.danh_sach[0].ket_luan, "Không cấp")

	def test_submit_sinh_so_cap(self):
		"""FR-12: phê duyệt (submit) BM28 → tự sinh bản ghi sổ cấp 'Chờ phát'."""
		khoa = _make_khoa("K-XHT-SC")
		row = {
			"ho_ten": "Nguyen Van C", "dk_thuoc_ds": 1, "dk_tham_du": 1, "dk_dat_kiem_tra": 1,
			"dk_hoan_phi": 1, "ket_luan": "Đủ điều kiện cấp C1",
		}
		d = self._xht(khoa.name, row)
		d.insert(ignore_permissions=True)
		d.submit()
		sc = frappe.db.get_value("VTTB So Cap", {"xet_hoan_thanh": d.name},
		                         ["loai", "ho_ten", "trang_thai"], as_dict=True)
		self.assertTrue(sc, "Phải sinh bản ghi sổ cấp")
		self.assertEqual(sc.loai, "C1")
		self.assertEqual(sc.ho_ten, "Nguyen Van C")
		self.assertEqual(sc.trang_thai, "Chờ phát")
