# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa
from lms_vienttb.education_bridge import chot_danh_sach_lop


class TestEducationBridge(FrappeTestCase):
	def test_chot_danh_sach_tao_student_va_group(self):
		"""FR-05/QT09: chốt danh sách → tạo Student + Student Group + link về khóa."""
		khoa = _make_khoa("K-BR-1")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "X", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		for i in range(2):
			frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
			                "ho_ten": f"Nguyen Van {i}", "email": f"hv{i}@test.local",
			                "trang_thai": "Đủ điều kiện", "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		res = chot_danh_sach_lop(khoa.name)
		self.assertEqual(len(res["students"]), 2)
		self.assertTrue(res["student_group"])
		# Student Group có 2 học viên
		sg = frappe.get_doc("Student Group", res["student_group"])
		self.assertEqual(len(sg.students), 2)
		# khóa được link student_group
		self.assertEqual(frappe.db.get_value("VTTB Khoa Dao Tao", khoa.name, "student_group"), res["student_group"])
		# Student tự sinh Customer (Education hook)
		st = frappe.get_doc("Student", res["students"][0])
		self.assertTrue(frappe.db.exists("Customer", {"customer_name": st.student_name}))

	def test_idempotent(self):
		khoa = _make_khoa("K-BR-2")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "Y", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name, "ho_ten": "HV Idem",
		                "email": "idem@test.local", "trang_thai": "Đủ điều kiện",
		                "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		a = chot_danh_sach_lop(khoa.name)
		b = chot_danh_sach_lop(khoa.name)
		self.assertEqual(a["students"], b["students"])  # không tạo trùng Student
