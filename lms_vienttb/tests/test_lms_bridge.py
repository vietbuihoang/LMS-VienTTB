# Copyright (c) 2026, NIMEC and contributors
import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_dang_ky_hoc_vien.test_vttb_dang_ky_hoc_vien import _make_khoa
from lms_vienttb.lms_bridge import dong_bo_quiz, tim_dang_ky_theo_email


class TestLMSBridge(FrappeTestCase):
	def _dk(self, email):
		khoa = _make_khoa("K-LMS-1")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "X", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		return frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
		                       "ho_ten": "HV LMS", "email": email,
		                       "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)

	def test_dong_bo_diem_quiz_ve_dang_ky(self):
		"""FR-20: nộp quiz LMS → tự ghi điểm về đăng ký học viên (khớp theo email)."""
		dk = self._dk("quiz@test.local")
		# giả lập LMS Quiz Submission (không cần dựng full LMS course)
		res = dong_bo_quiz(frappe._dict({"member": "quiz@test.local", "percentage": 85}))
		self.assertEqual(res["dang_ky"], dk.name)
		self.assertTrue(res["dat"])
		dk.reload()
		self.assertEqual(dk.diem_kiem_tra, 85)

	def test_khong_khop_email_bo_qua(self):
		res = dong_bo_quiz(frappe._dict({"member": "khongton@test.local", "percentage": 90}))
		self.assertIsNone(res)
