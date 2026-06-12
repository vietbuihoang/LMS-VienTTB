# Copyright (c) 2026, NIMEC and contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


def _make_gv(ma, trang_thai):
	if frappe.db.exists("VTTB Giang Vien", ma):
		frappe.delete_doc("VTTB Giang Vien", ma, force=1)
	return frappe.get_doc({
		"doctype": "VTTB Giang Vien", "ma_gv": ma, "ho_ten": "GV " + ma,
		"loai_gv": "Thỉnh giảng", "don_vi": "Khoa CN TBYT", "trang_thai": trang_thai,
		"ngay_cap_nhat_ho_so": "2026-06-12",
		"minh_chung": [{"muc": "Lý lịch khoa học", "co": 1}],
	}).insert(ignore_permissions=True)


def _make_ct(ma, ban_hanh):
	if frappe.db.exists("VTTB Chuong Trinh", ma):
		old = frappe.get_doc("VTTB Chuong Trinh", ma)
		if old.docstatus == 1:
			old.cancel()
		frappe.delete_doc("VTTB Chuong Trinh", ma, force=1)
	qd = None
	if ban_hanh:
		qd = frappe.get_doc({
			"doctype": "VTTB Quyet Dinh", "loai_qd": "Ban hành chương trình-tài liệu",
			"loai_qd_ma": "CT", "trich_yeu": "QD test " + ma, "nguoi_ky": "Administrator",
		}).insert(ignore_permissions=True)
		qd.submit()
	ct = frappe.get_doc({
		"doctype": "VTTB Chuong Trinh", "ma_chuong_trinh": ma, "ten_chuong_trinh": "CT " + ma,
		"loai": "ĐTLT", "tong_so_tiet": 48, "tiet_lt": 24, "tiet_th": 24,
		"quyet_dinh_ban_hanh": qd.name if qd else None,
		"bai_hoc": [{"stt": 1, "ten_bai": "Bai 1", "tong_tiet": 48, "tiet_lt": 24, "tiet_th": 24}],
	}).insert(ignore_permissions=True)
	if ban_hanh:
		ct.submit()
	return ct


class TestVTTBKhoaDaoTao(FrappeTestCase):
	def _khoa(self, ma_khoa, ct_name, gv_name):
		return frappe.get_doc({
			"doctype": "VTTB Khoa Dao Tao", "ma_khoa": ma_khoa, "ten_khoa": "Khoa " + ma_khoa,
			"chuong_trinh": ct_name, "loai_hinh": "A1 - ĐTLT cán bộ y tế", "hinh_thuc": "Tại Viện",
			"tu_ngay": "2026-09-01", "den_ngay": "2026-09-12", "dia_diem": "Tru so",
			"so_hv_toi_thieu": 20, "so_hv_toi_da": 40, "muc_thu": 5500000,
			"chu_nhiem_lop": "Administrator", "trang_thai_van_hanh": "Chuẩn bị",
			"giang_vien": [{"giang_vien": gv_name, "bai_giang": "Bai 1", "tiet_lt": 6, "vai_tro": "GV chính"}],
			"du_toan": [{"khoan_muc": "Thù lao GV/trợ giảng", "du_toan": 1000000}],
		})

	def test_blocked_when_chuong_trinh_chua_ban_hanh(self):
		"""Chặn mở khóa nếu chương trình chưa Đã ban hành (Điều 13 TT 22/2013)."""
		ct = _make_ct("CT-TEST-NB", ban_hanh=False)
		gv = _make_gv("GV-TEST-DC", "Đạt chuẩn")
		with self.assertRaises(frappe.ValidationError):
			self._khoa("K-TEST-1", ct.name, gv.name).insert(ignore_permissions=True)

	def test_blocked_when_giang_vien_chua_dat_chuan(self):
		"""Chặn gán giảng viên chưa Đạt chuẩn vào khóa (FR-04)."""
		ct = _make_ct("CT-TEST-BH", ban_hanh=True)
		gv = _make_gv("GV-TEST-CD", "Chờ duyệt")
		with self.assertRaises(frappe.ValidationError):
			self._khoa("K-TEST-2", ct.name, gv.name).insert(ignore_permissions=True)

	def test_ok_when_ct_ban_hanh_and_gv_dat_chuan(self):
		"""Mở khóa thành công khi CT đã ban hành và GV đạt chuẩn."""
		ct = _make_ct("CT-TEST-OK", ban_hanh=True)
		gv = _make_gv("GV-TEST-OK", "Đạt chuẩn")
		k = self._khoa("K-TEST-3", ct.name, gv.name)
		k.insert(ignore_permissions=True)
		self.assertEqual(k.name, "K-TEST-3")

	def test_submit_blocked_khi_thieu_du_toan(self):
		"""Khóa nháp (sinh tự động) chưa hoàn thiện BM03 không được submit/khai giảng."""
		ct = _make_ct("CT-SUB", ban_hanh=True)
		gv = _make_gv("GV-SUB", "Đạt chuẩn")
		k = self._khoa("K-SUB-1", ct.name, gv.name)
		k.du_toan = []  # thiếu dự toán (bắt buộc trước khi submit)
		k.insert(ignore_permissions=True)
		with self.assertRaises(frappe.ValidationError):
			k.submit()

	def test_submit_ok_khi_du_bm03(self):
		"""Đủ chủ nhiệm + giảng viên + dự toán → submit (khai giảng) được."""
		ct = _make_ct("CT-SUB2", ban_hanh=True)
		gv = _make_gv("GV-SUB2", "Đạt chuẩn")
		k = self._khoa("K-SUB-2", ct.name, gv.name)
		k.insert(ignore_permissions=True)
		k.submit()
		self.assertEqual(k.docstatus, 1)

	def test_a6_submit_yeu_cau_hop_dong(self):
		"""Khóa A6 (đặt hàng) không được khai giảng khi chưa có hợp đồng (FR-18/QT31)."""
		ct = _make_ct("CT-A6", ban_hanh=True)
		gv = _make_gv("GV-A6", "Đạt chuẩn")
		k = self._khoa("K-A6-1", ct.name, gv.name)
		k.loai_hinh = "A6 - Đào tạo đặt hàng"
		k.insert(ignore_permissions=True)
		with self.assertRaises(frappe.ValidationError):
			k.submit()
		# có hợp đồng → submit được
		hd = frappe.get_doc({
			"doctype": "VTTB Hop Dong Dao Tao", "so_hop_dong": "HD-A6-001",
			"ben_dat_hang": "BV Tinh", "gia_tri": 100000000,
		}).insert(ignore_permissions=True)
		k.reload()
		k.hop_dong = hd.name
		k.submit()
		self.assertEqual(k.docstatus, 1)

	def _make_chunhiem(self, email):
		if not frappe.db.exists("User", email):
			frappe.get_doc({
				"doctype": "User", "email": email, "first_name": email.split("@")[0],
				"send_welcome_email": 0, "roles": [{"role": "VTTB Chu Nhiem Lop"}],
			}).insert(ignore_permissions=True)
		return email

	def test_chu_nhiem_lop_sees_only_own_courses(self):
		"""Row-level: Chủ nhiệm lớp chỉ thấy khóa mình phụ trách (BM49, need-to-know)."""
		ct = _make_ct("CT-PERM", ban_hanh=True)
		gv = _make_gv("GV-PERM", "Đạt chuẩn")
		a = self._make_chunhiem("chunhiem.a@test.local")
		b = self._make_chunhiem("chunhiem.b@test.local")
		ka = self._khoa("K-PERM-A", ct.name, gv.name)
		ka.chu_nhiem_lop = a
		ka.insert(ignore_permissions=True)
		kb = self._khoa("K-PERM-B", ct.name, gv.name)
		kb.chu_nhiem_lop = b
		kb.insert(ignore_permissions=True)
		try:
			frappe.set_user(a)
			names = [d.name for d in frappe.get_list("VTTB Khoa Dao Tao", limit_page_length=0)]
		finally:
			frappe.set_user("Administrator")
		self.assertIn("K-PERM-A", names)
		self.assertNotIn("K-PERM-B", names)
