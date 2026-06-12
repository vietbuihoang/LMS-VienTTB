# Copyright (c) 2026, NIMEC and contributors
import frappe
from frappe.tests.utils import FrappeTestCase
from lms_vienttb.lms_vienttb.doctype.vttb_khoa_dao_tao.test_vttb_khoa_dao_tao import _make_ct, _make_gv
from lms_vienttb.finance import tach_cu_phap_ck, khop_dang_ky, ghi_nhan_thu


def _khoa_ma(ma_khoa):
	ct = _make_ct("CT-PAY", ban_hanh=True)
	gv = _make_gv("GV-PAY", "Đạt chuẩn")
	if frappe.db.exists("VTTB Khoa Dao Tao", ma_khoa):
		frappe.delete_doc("VTTB Khoa Dao Tao", ma_khoa, force=1)
	return frappe.get_doc({
		"doctype": "VTTB Khoa Dao Tao", "ma_khoa": ma_khoa, "ten_khoa": "Khoa Pay",
		"chuong_trinh": ct.name, "loai_hinh": "A1 - ĐTLT cán bộ y tế", "hinh_thuc": "Tại Viện",
		"tu_ngay": "2026-09-01", "den_ngay": "2026-09-12", "dia_diem": "HN",
		"so_hv_toi_thieu": 20, "so_hv_toi_da": 40, "muc_thu": 5500000, "chu_nhiem_lop": "Administrator",
		"trang_thai_van_hanh": "Tuyển sinh",
		"giang_vien": [{"giang_vien": gv.name, "vai_tro": "GV chính"}],
	}).insert(ignore_permissions=True)


class TestPayment(FrappeTestCase):
	def test_tach_cu_phap(self):
		p = tach_cu_phap_ck("QLTBYT48-26-01_Nguyen Van A_0912345678")
		self.assertEqual(p["ma_khoa"], "QLTBYT48-26-01")
		self.assertEqual(p["ho_ten"], "Nguyen Van A")
		self.assertEqual(p["sdt"], "0912345678")

	def test_khop_dang_ky_theo_cu_phap(self):
		khoa = _khoa_ma("PAY-26-01")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "X", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		dk = frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
		                     "ho_ten": "Tran Thi B", "sdt": "0987654321",
		                     "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		matched = khop_dang_ky("PAY-26-01_Tran Thi B_0987654321")
		self.assertEqual(matched, dk.name)
		self.assertIsNone(khop_dang_ky("KHONGCO-99-99_Ai Do_0000"))

	def test_ghi_nhan_thu_tao_payment_entry(self):
		khoa = _khoa_ma("PAY-26-02")
		consent = frappe.get_doc({"doctype": "VTTB Dong Y DLCN", "ho_ten": "Y", "phien_ban_bm41": "1.0",
		                          "kenh": "Web Form", "md_quan_ly_lop": 1}).insert(ignore_permissions=True)
		dk = frappe.get_doc({"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa.name,
		                     "ho_ten": "HV Pay", "email": "pay@test.local",
		                     "dong_y_dlcn": consent.name}).insert(ignore_permissions=True)
		pe_name = ghi_nhan_thu(dk.name, so_tien=5500000)
		pe = frappe.get_doc("Payment Entry", pe_name)
		self.assertEqual(pe.docstatus, 1)
		self.assertEqual(pe.paid_amount, 5500000)
