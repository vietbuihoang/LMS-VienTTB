# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_khoa_dao_tao.test_vttb_khoa_dao_tao import _make_ct, _make_gv


class TestVTTBDeXuatMoKhoa(FrappeTestCase):
	def _de_xuat(self, ct_name, gv_name):
		return frappe.get_doc({
			"doctype": "VTTB De Xuat Mo Khoa", "che_do": "Mở khóa cụ thể",
			"ten_khoa": "Quan ly TBYT K-test", "loai_hinh": "A1 - ĐTLT cán bộ y tế",
			"chuong_trinh": ct_name, "can_cu_nhu_cau": "Khảo sát nhu cầu",
			"doi_tuong_dieu_kien": "Cán bộ y tế", "so_luong": 30, "muc_thu_de_xuat": 5500000,
			"hinh_thuc": "Tại Viện", "tu_ngay": "2026-09-01", "den_ngay": "2026-09-12",
			"dia_diem": "Tru so 40 Phuong Mai", "loai_van_ban_xn": "C1",
			"giang_vien_du_kien": [{"giang_vien": gv_name, "bai_giang": "Tong quan", "vai_tro": "GV chính"}],
		})

	def test_submit_de_xuat_creates_khoa_dao_tao(self):
		"""FR-02: phê duyệt (submit) đề xuất → tự sinh VTTB Khoa Dao Tao kế thừa thông tin."""
		ct = _make_ct("CT-DX-OK", ban_hanh=True)
		gv = _make_gv("GV-DX-OK", "Đạt chuẩn")
		dx = self._de_xuat(ct.name, gv.name)
		dx.insert(ignore_permissions=True)
		dx.submit()

		khoa_name = frappe.db.get_value("VTTB Khoa Dao Tao", {"de_xuat": dx.name}, "name")
		self.assertTrue(khoa_name, "Phải sinh VTTB Khoa Dao Tao từ đề xuất")
		khoa = frappe.get_doc("VTTB Khoa Dao Tao", khoa_name)
		self.assertEqual(khoa.chuong_trinh, ct.name)
		self.assertEqual(khoa.muc_thu, 5500000)
		self.assertEqual(len(khoa.giang_vien), 1)
		self.assertEqual(khoa.giang_vien[0].giang_vien, gv.name)
		self.assertIn(ct.name, khoa.ma_khoa)  # mã khóa dẫn xuất từ mã chương trình
