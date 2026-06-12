# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBDeXuatMoKhoa(Document):
	def on_submit(self):
		"""FR-02/QT02: phê duyệt đề xuất → tự sinh hồ sơ khóa đào tạo (trục)."""
		self.tao_khoa_dao_tao()

	def tao_khoa_dao_tao(self):
		if frappe.db.exists("VTTB Khoa Dao Tao", {"de_xuat": self.name}):
			return

		yy = str(frappe.utils.getdate(self.tu_ngay).year)[-2:] if self.tu_ngay else ""
		prefix = "{0}-{1}-".format(self.chuong_trinh, yy)
		seq = frappe.db.count("VTTB Khoa Dao Tao", {"ma_khoa": ["like", prefix + "%"]}) + 1
		ma_khoa = "{0}{1:02d}".format(prefix, seq)

		khoa = frappe.get_doc({
			"doctype": "VTTB Khoa Dao Tao",
			"ma_khoa": ma_khoa,
			"ten_khoa": self.ten_khoa,
			"de_xuat": self.name,
			"chuong_trinh": self.chuong_trinh,
			"loai_hinh": self.loai_hinh,
			"hinh_thuc": self.hinh_thuc or "Tại Viện",
			"loai_van_ban_xn": self.loai_van_ban_xn,
			"tu_ngay": self.tu_ngay,
			"den_ngay": self.den_ngay,
			"dia_diem": self.dia_diem,
			"so_hv_toi_thieu": self.so_luong or 20,
			"so_hv_toi_da": self.so_luong or 40,
			"muc_thu": self.muc_thu_de_xuat,
			"chu_nhiem_lop": self.owner,  # TTĐT phân công lại chủ nhiệm thực tế ở bước BM18
			"trang_thai_van_hanh": "Chuẩn bị",
			"giang_vien": [
				{"giang_vien": r.giang_vien, "bai_giang": r.bai_giang,
				 "tiet_lt": r.tiet_lt, "tiet_th": r.tiet_th, "vai_tro": r.vai_tro}
				for r in self.giang_vien_du_kien
			],
		})
		khoa.insert(ignore_permissions=True)
		frappe.msgprint(_("Đã sinh hồ sơ khóa đào tạo {0} từ đề xuất.").format(khoa.name))
