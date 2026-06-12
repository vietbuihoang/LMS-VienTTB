# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa
from lms_vienttb.finance import tao_hoa_don_dao_tao
from lms_vienttb.hddt import phat_hanh_hddt


class TestHDDT(FrappeTestCase):
	def _si(self):
		khoa = _make_khoa("K-HDDT-1")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "X", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		dk = frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
		                     "ho_ten": "HV HDDT", "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		si = frappe.get_doc("Sales Invoice", tao_hoa_don_dao_tao(dk.name))
		si.submit()
		return si

	def test_phat_hanh_hddt_ghi_log_va_cap_nhat_si(self):
		"""FR-07: phát hành HĐĐT → có số hóa đơn, log 'Thành công', SI cập nhật trạng thái."""
		si = self._si()
		so_hd = phat_hanh_hddt(si.name)
		self.assertTrue(so_hd)
		log = frappe.db.get_value("VTTB HDDT Log", {"sales_invoice": si.name},
		                          ["trang_thai", "so_hoa_don"], as_dict=True)
		self.assertEqual(log.trang_thai, "Thành công")
		self.assertEqual(log.so_hoa_don, so_hd)
		si.reload()
		self.assertEqual(si.vttb_hddt_so_hoa_don, so_hd)
		self.assertEqual(si.vttb_hddt_trang_thai, "Đã phát hành")

	def test_idempotent(self):
		si = self._si()
		a = phat_hanh_hddt(si.name)
		b = phat_hanh_hddt(si.name)
		self.assertEqual(a, b)
		self.assertEqual(frappe.db.count("VTTB HDDT Log", {"sales_invoice": si.name}), 1)
