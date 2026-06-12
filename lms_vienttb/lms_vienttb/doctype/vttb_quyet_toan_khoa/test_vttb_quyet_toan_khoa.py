# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa
from lms_vienttb.finance import tao_hoa_don_dao_tao


class TestVTTBQuyetToanKhoa(FrappeTestCase):
	def test_tong_hop_doanh_thu_tu_sales_invoice(self):
		"""FR-21: quyết toán tự tổng hợp doanh thu từ Sales Invoice của khóa (mức thu × số HV)."""
		khoa = _make_khoa("K-QT-1")  # muc_thu 5,500,000
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "X", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		for i in range(2):
			dk = frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
			                     "ho_ten": f"HV QT {i}", "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
			si = frappe.get_doc("Sales Invoice", tao_hoa_don_dao_tao(dk.name))
			si.submit()
		qt = frappe.get_doc({"doctype": "VTTB Quyet Toan Khoa", "khoa_dao_tao": khoa.name, "tong_chi": 4000000})
		qt.tong_hop()
		self.assertEqual(qt.tong_doanh_thu, 11000000)  # 2 × 5,500,000
		self.assertEqual(qt.chenh_lech, 7000000)        # 11,000,000 - 4,000,000
