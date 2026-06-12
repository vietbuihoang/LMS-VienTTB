# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa
from lms_vienttb.finance import tao_hoa_don_dao_tao


class TestFinance(FrappeTestCase):
	def test_sinh_sales_invoice_tu_dang_ky(self):
		"""FR-06: từ đăng ký Đủ điều kiện → sinh Sales Invoice học phí (mức thu của khóa)."""
		khoa = _make_khoa("K-FIN-1")  # muc_thu 5,500,000
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "HV Fin",
		                          "phien_ban_bm41": "1.0", "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		dk = frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
		                     "ho_ten": "HV Fin", "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		si_name = tao_hoa_don_dao_tao(dk.name)
		si = frappe.get_doc("Sales Invoice", si_name)
		self.assertEqual(si.vttb_khoa_dao_tao, khoa.name)
		self.assertEqual(si.net_total, 5500000)
		dk.reload()
		self.assertEqual(dk.sales_invoice, si_name)
		# idempotent: gọi lại không tạo hóa đơn mới
		self.assertEqual(tao_hoa_don_dao_tao(dk.name), si_name)
