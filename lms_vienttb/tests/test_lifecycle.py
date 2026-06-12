# Copyright (c) 2026, NIMEC and contributors
# Test tích hợp end-to-end vòng đời khóa học (BA §12.2 — kịch bản đầu-cuối khóa A1).
# Mục tiêu: bắt lỗi CHỨC NĂNG khi chuỗi automation + workflow chạy nối nhau như dùng thật.

import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.model.workflow import apply_workflow


def _ensure_master():
	"""QĐ ban hành + chương trình 'Đã ban hành' + giảng viên 'Đạt chuẩn'."""
	if not frappe.db.exists("VTTB Quyet Dinh", {"trich_yeu": "QD ban hanh CT lifecycle"}):
		qd = frappe.get_doc({
			"doctype": "VTTB Quyet Dinh", "loai_qd": "Ban hành chương trình-tài liệu",
			"loai_qd_ma": "CT", "trich_yeu": "QD ban hanh CT lifecycle", "nguoi_ky": "Administrator",
		}).insert(ignore_permissions=True)
		qd.submit()
	qd_name = frappe.db.get_value("VTTB Quyet Dinh", {"trich_yeu": "QD ban hanh CT lifecycle"})

	if not frappe.db.exists("VTTB Chuong Trinh", "LC-QLTBYT-48"):
		ct = frappe.get_doc({
			"doctype": "VTTB Chuong Trinh", "ma_chuong_trinh": "LC-QLTBYT-48",
			"ten_chuong_trinh": "Quan ly TBYT (lifecycle)", "loai": "ĐTLT",
			"tong_so_tiet": 48, "tiet_lt": 24, "tiet_th": 24, "quyet_dinh_ban_hanh": qd_name,
			"bai_hoc": [{"stt": 1, "ten_bai": "Tong quan", "tong_tiet": 48, "tiet_lt": 24, "tiet_th": 24}],
		}).insert(ignore_permissions=True)
		ct.submit()

	if not frappe.db.exists("VTTB Giang Vien", "GV-LC-001"):
		frappe.get_doc({
			"doctype": "VTTB Giang Vien", "ma_gv": "GV-LC-001", "ho_ten": "TS Lifecycle",
			"loai_gv": "Thỉnh giảng", "don_vi": "Khoa CN TBYT", "trang_thai": "Đạt chuẩn",
			"ngay_cap_nhat_ho_so": "2026-06-12",
			"minh_chung": [{"muc": "Lý lịch khoa học", "co": 1}],
		}).insert(ignore_permissions=True)
	return "LC-QLTBYT-48", "GV-LC-001"


class TestLifecycle(FrappeTestCase):
	def test_full_lifecycle_a1(self):
		ct, gv = _ensure_master()

		# 1) FR-02: Đề xuất mở khóa → submit → tự sinh Khóa đào tạo
		dx = frappe.get_doc({
			"doctype": "VTTB De Xuat Mo Khoa", "che_do": "Mở khóa cụ thể",
			"ten_khoa": "Khoa A1 lifecycle", "loai_hinh": "A1 - ĐTLT cán bộ y tế",
			"chuong_trinh": ct, "can_cu_nhu_cau": "Khao sat", "doi_tuong_dieu_kien": "CBYT",
			"so_luong": 30, "muc_thu_de_xuat": 5500000, "hinh_thuc": "Tại Viện",
			"tu_ngay": "2026-10-01", "den_ngay": "2026-10-12", "dia_diem": "Ha Noi",
			"loai_van_ban_xn": "C1",
			"giang_vien_du_kien": [{"giang_vien": gv, "bai_giang": "Tong quan", "vai_tro": "GV chính"}],
		})
		dx.insert(ignore_permissions=True)
		dx.submit()
		khoa = frappe.db.get_value("VTTB Khoa Dao Tao", {"de_xuat": dx.name}, "name")
		self.assertTrue(khoa, "FR-02: phải tự sinh khóa từ đề xuất")

		# 2) FR-05: Đăng ký học viên (có consent) trên khóa vừa sinh
		consent = frappe.get_doc({
			"doctype": "VTTB Dong Y DLCN", "ho_ten": "HV Lifecycle", "phien_ban_bm41": "1.0",
			"kenh": "Web Form", "md_quan_ly_lop": 1,
		}).insert(ignore_permissions=True)
		dk = frappe.get_doc({
			"doctype": "VTTB Dang Ky Hoc Vien", "khoa_dao_tao": khoa, "ho_ten": "HV Lifecycle",
			"dong_y_dlcn": consent.name,
		})
		dk.insert(ignore_permissions=True)
		self.assertTrue(dk.ma_hv, "FR-05: phải cấp mã HV")

		# 3) FR-09: Biên bản khai giảng + nhật ký buổi học
		frappe.get_doc({
			"doctype": "VTTB Bien Ban Lop", "khoa_dao_tao": khoa, "loai": "Khai giảng",
			"ngay": "2026-10-01",
		}).insert(ignore_permissions=True)

		# 4) FR-11→12: Xét hoàn thành (đủ 4 ĐK) → submit → tự sinh Sổ cấp 'Chờ phát'
		xht = frappe.get_doc({
			"doctype": "VTTB Xet Hoan Thanh", "khoa_dao_tao": khoa, "ngay_xet": "2026-10-13",
			"danh_sach": [{
				"ho_ten": "HV Lifecycle", "dang_ky": dk.name, "dk_thuoc_ds": 1, "dk_tham_du": 1,
				"dk_dat_kiem_tra": 1, "dk_hoan_phi": 1, "ket_luan": "Đủ điều kiện cấp C1",
			}],
		})
		xht.insert(ignore_permissions=True)
		xht.submit()
		so_cap = frappe.db.get_value("VTTB So Cap", {"xet_hoan_thanh": xht.name},
		                             ["name", "loai", "trang_thai", "so_hieu"], as_dict=True)
		self.assertTrue(so_cap, "FR-12: phải tự sinh sổ cấp")
		self.assertEqual(so_cap.loai, "C1")
		self.assertEqual(so_cap.trang_thai, "Chờ phát")

		# 5) Chứng chỉ render được (Print Format BM29)
		html = frappe.get_print("VTTB So Cap", so_cap.name, print_format="BM29 Chung Chi")
		self.assertIn("HV Lifecycle", html)
		self.assertIn("CHỨNG CHỈ", html)

		# 6) Sổ cấp cấm xóa (tính bất biến của sổ)
		with self.assertRaises(frappe.ValidationError):
			frappe.delete_doc("VTTB So Cap", so_cap.name, force=1)

	def test_workflow_transition_de_xuat(self):
		"""Kiểm tra workflow WF-02 chuyển trạng thái thật (không chỉ .submit() trực tiếp)."""
		ct, gv = _ensure_master()
		# cấp đủ role cho Administrator để đi hết các bước workflow
		admin = frappe.get_doc("User", "Administrator")
		for r in ["VTTB TTDT Manager", "VTTB QLKH Manager", "VTTB TCKT Ke Toan", "VTTB Vien Truong"]:
			if not any(x.role == r for x in admin.roles):
				admin.append("roles", {"role": r})
		admin.save(ignore_permissions=True)

		dx = frappe.get_doc({
			"doctype": "VTTB De Xuat Mo Khoa", "che_do": "Mở khóa cụ thể",
			"ten_khoa": "Khoa WF", "loai_hinh": "A1 - ĐTLT cán bộ y tế", "chuong_trinh": ct,
			"can_cu_nhu_cau": "x", "doi_tuong_dieu_kien": "x", "so_luong": 25,
			"muc_thu_de_xuat": 5000000, "hinh_thuc": "Tại Viện",
			"tu_ngay": "2026-11-01", "den_ngay": "2026-11-10", "dia_diem": "HN", "loai_van_ban_xn": "C1",
			"giang_vien_du_kien": [{"giang_vien": gv, "vai_tro": "GV chính"}],
		}).insert(ignore_permissions=True)
		self.assertEqual(dx.workflow_state, "Dự thảo")
		for action in ["Trình thẩm định", "Đạt điều kiện", "Đạt giá", "Phê duyệt"]:
			dx = apply_workflow(dx, action)
		self.assertEqual(dx.workflow_state, "Đã phê duyệt")
		self.assertEqual(dx.docstatus, 1)
		# automation vẫn chạy qua workflow submit
		self.assertTrue(frappe.db.exists("VTTB Khoa Dao Tao", {"de_xuat": dx.name}),
		                "Automation sinh khóa phải chạy cả khi submit qua workflow")


class TestScenarios(FrappeTestCase):
	"""Các kịch bản đầu-cuối bắt buộc còn lại (BA §12.2)."""

	def test_a5_hoi_thao_cap_gcn(self):
		"""Hội thảo A5: bế mạc → GCN cho đại biểu có mặt, áp trần tiết, render được."""
		ht = frappe.get_doc({
			"doctype": "VTTB Hoi Thao", "ten_su_kien": "Hoi thao vong doi TBYT",
			"tu_ngay": "2026-09-20", "den_ngay": "2026-09-20", "so_tiet_quy_doi": 4,
			"dai_bieu": [
				{"ho_ten": "DB A", "vai_tro": "Báo cáo", "so_tiet": 8, "co_mat": 1},
				{"ho_ten": "DB B", "vai_tro": "Tham dự", "so_tiet": 4, "co_mat": 1},
				{"ho_ten": "DB Vang", "vai_tro": "Tham dự", "so_tiet": 4, "co_mat": 0},
			],
		})
		ht.insert(ignore_permissions=True)
		ht.submit()
		gcn = frappe.get_all("VTTB So Cap", filters={"hoi_thao": ht.name}, fields=["name", "ho_ten", "loai"])
		ten = sorted(g.ho_ten for g in gcn)
		self.assertEqual(ten, ["DB A", "DB B"])  # chỉ người có mặt
		self.assertTrue(all(g.loai == "C3" for g in gcn))
		html = frappe.get_print("VTTB So Cap", gcn[0].name, print_format="BM29 Chung Chi")
		self.assertIn("GIẤY CHỨNG NHẬN", html)  # C3 → GCN, không phải "CHỨNG CHỈ"

	def test_a6_dat_hang_yeu_cau_hop_dong(self):
		"""Khóa A6 đặt hàng: không khai giảng khi thiếu hợp đồng; có hợp đồng → submit OK."""
		ct, gv = _ensure_master()
		hd = frappe.get_doc({
			"doctype": "VTTB Hop Dong Dao Tao", "so_hop_dong": "HD-SC-A6",
			"ben_dat_hang": "BV Tinh X", "gia_tri": 200000000,
		}).insert(ignore_permissions=True)
		khoa = frappe.get_doc({
			"doctype": "VTTB Khoa Dao Tao", "ma_khoa": "A6-SCENARIO", "ten_khoa": "Khoa dat hang",
			"chuong_trinh": ct, "loai_hinh": "A6 - Đào tạo đặt hàng", "hinh_thuc": "Tại Viện",
			"tu_ngay": "2026-11-01", "den_ngay": "2026-11-10", "dia_diem": "BV Tinh X",
			"so_hv_toi_thieu": 20, "so_hv_toi_da": 40, "muc_thu": 6000000, "chu_nhiem_lop": "Administrator",
			"trang_thai_van_hanh": "Chuẩn bị",
			"giang_vien": [{"giang_vien": gv, "vai_tro": "GV chính"}],
			"du_toan": [{"khoan_muc": "Thù lao GV/trợ giảng", "du_toan": 50000000}],
		})
		khoa.insert(ignore_permissions=True)
		with self.assertRaises(frappe.ValidationError):
			khoa.submit()
		khoa.reload()
		khoa.hop_dong = hd.name
		khoa.submit()
		self.assertEqual(khoa.docstatus, 1)

	def test_thu_hoi_va_chan_cap_lai(self):
		"""Thu hồi chứng chỉ → sổ 'Đã thu hồi' → chặn cấp lại (chống hợp pháp hóa)."""
		sc = frappe.get_doc({"doctype": "VTTB So Cap", "loai": "C1", "ho_ten": "HV Scenario",
		                     "nam": 2045, "trang_thai": "Đã phát"}).insert(ignore_permissions=True)
		th = frappe.get_doc({"doctype": "VTTB Thu Hoi", "so_cap": sc.name, "ly_do": "Gian lận"})
		th.insert(ignore_permissions=True)
		th.submit()
		self.assertEqual(frappe.db.get_value("VTTB So Cap", sc.name, "trang_thai"), "Đã thu hồi")
		cl = frappe.get_doc({"doctype": "VTTB Cap Lai Dieu Chinh", "so_cap_goc": sc.name,
		                     "loai": "Cấp lại", "ly_do": "x"})
		with self.assertRaises(frappe.ValidationError):
			cl.insert(ignore_permissions=True)
