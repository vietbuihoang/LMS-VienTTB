# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_khoa_dao_tao.test_vttb_khoa_dao_tao import _make_ct, _make_gv


def _make_khoa(ma_khoa):
	ct = _make_ct("CT-DK", ban_hanh=True)
	gv = _make_gv("GV-DK", "Đạt chuẩn")
	if frappe.db.exists("VTTB Khoa Dao Tao", ma_khoa):
		frappe.delete_doc("VTTB Khoa Dao Tao", ma_khoa, force=1)
	return frappe.get_doc({
		"doctype": "VTTB Khoa Dao Tao", "ma_khoa": ma_khoa, "ten_khoa": "Khoa " + ma_khoa,
		"chuong_trinh": ct.name, "loai_hinh": "A1 - ĐTLT cán bộ y tế", "hinh_thuc": "Tại Viện",
		"tu_ngay": "2026-09-01", "den_ngay": "2026-09-12", "dia_diem": "Tru so",
		"so_hv_toi_thieu": 20, "so_hv_toi_da": 40, "muc_thu": 5500000,
		"chu_nhiem_lop": "Administrator", "trang_thai_van_hanh": "Tuyển sinh",
		"giang_vien": [{"giang_vien": gv.name, "bai_giang": "B1", "vai_tro": "GV chính"}],
	}).insert(ignore_permissions=True)


def _make_consent():
	return frappe.get_doc({
		"doctype": "VTTB Dong Y DLCN", "ho_ten": "Nguyen Van A", "email": "a@test.local",
		"phien_ban_bm41": "1.0", "kenh": "Web Form", "md_quan_ly_lop": 1,
	}).insert(ignore_permissions=True)


class TestVTTBDangKyHocVien(FrappeTestCase):
	def test_blocked_without_consent(self):
		"""Chặn cứng DLCN: không lưu đăng ký nếu chưa có đồng ý BM40 (Phần 7 Điều 3)."""
		khoa = _make_khoa("K-DK-1")
		dk = frappe.get_doc({
			"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name, "ho_ten": "Nguyen Van A",
		})
		with self.assertRaises(frappe.ValidationError):
			dk.insert(ignore_permissions=True)

	def test_web_form_consent_inline_tu_sinh_consent(self):
		"""Đăng ký qua Web Form: tích ô đồng ý inline → tự sinh bản ghi VTTB Dong Y DLCN."""
		khoa = _make_khoa("K-WF-1")
		dk = frappe.get_doc({
			"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name, "ho_ten": "HV Web",
			"email": "web@test.local", "xac_nhan_dong_y": 1, "dy_cong_khai_cc": 1,
		})
		dk.insert(ignore_permissions=True)
		self.assertTrue(dk.dong_y_dlcn, "Phải tự sinh consent từ ô đồng ý inline")
		consent = frappe.get_doc("VTTB Dong Y DLCN", dk.dong_y_dlcn)
		self.assertEqual(consent.md_cong_khai_cc, 1)
		self.assertEqual(consent.kenh, "Web Form")

	def test_ok_with_consent_assigns_ma_hv(self):
		"""Có đồng ý hợp lệ → lưu được và tự cấp mã học viên."""
		khoa = _make_khoa("K-DK-2")
		consent = _make_consent()
		dk = frappe.get_doc({
			"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
			"ho_ten": "Nguyen Van A", "dong_y_dlcn": consent.name,
		})
		dk.insert(ignore_permissions=True)
		self.assertTrue(dk.ma_hv)
		self.assertTrue(dk.ma_hv.startswith("HV-"))
