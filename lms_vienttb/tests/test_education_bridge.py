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


class TestDiemDanh(FrappeTestCase):
	def test_tong_hop_ty_le_va_nguong_20(self):
		"""FR-10: tỷ lệ tham dự theo số tiết; vắng > 20% → không đủ điều kiện dự kiểm tra."""
		from lms_vienttb.education_bridge import chot_danh_sach_lop, tong_hop_diem_danh
		khoa = _make_khoa("K-DD-1")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "Z", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		for i in range(2):
			frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
			                "ho_ten": f"HV DD {i}", "email": f"dd{i}@test.local",
			                "trang_thai": "Đủ điều kiện", "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		# Education: Student Attendance cần Holiday List mặc định cho Company
		hl = "VTTB Test HL"
		if not frappe.db.exists("Holiday List", hl):
			frappe.get_doc({"doctype": "Holiday List", "holiday_list_name": hl,
			                "from_date": "2026-01-01", "to_date": "2026-12-31"}).insert(ignore_permissions=True)
		for c in frappe.get_all("Company", pluck="name"):
			frappe.db.set_value("Company", c, "default_holiday_list", hl)
		res = chot_danh_sach_lop(khoa.name)
		sg = res["student_group"]
		s0, s1 = res["students"]
		# HV0: 2 buổi có mặt (8 tiết/8) = 100%; HV1: 1 có mặt + 1 vắng (4/8) = 50%
		def att(student, status, tiet, day):
			frappe.get_doc({"doctype": "Student Attendance", "student": student, "student_group": sg,
			                "date": f"2026-10-{day:02d}", "status": status, "vttb_so_tiet": tiet}).insert(ignore_permissions=True)
		att(s0, "Present", 4, 1); att(s0, "Present", 4, 2)
		att(s1, "Present", 4, 1); att(s1, "Absent", 4, 2)
		agg = tong_hop_diem_danh(sg)
		self.assertEqual(agg[s0]["ty_le"], 100.0)
		self.assertTrue(agg[s0]["du_dieu_kien_du_kiem_tra"])
		self.assertEqual(agg[s1]["ty_le"], 50.0)
		self.assertFalse(agg[s1]["du_dieu_kien_du_kiem_tra"])
