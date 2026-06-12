# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBXetHoanThanh(Document):
	def validate(self):
		self.validate_dieu_kien_cap()

	def on_submit(self):
		"""QT17→QT18: phê duyệt BM28 → tự sinh bản ghi sổ cấp 'Chờ phát' cho người được cấp."""
		self.sinh_so_cap()

	def sinh_so_cap(self):
		ten_khoa = frappe.db.get_value("VTTB Khoa Dao Tao", self.khoa_dao_tao, "ten_khoa")
		for r in self.danh_sach:
			kl = r.ket_luan or ""
			if not (kl.startswith("Đủ điều kiện cấp") or kl.startswith("Chỉ cấp")):
				continue
			loai = "C1" if "C1" in kl else ("C3" if "C3" in kl else "C4")
			frappe.get_doc({
				"doctype": "VTTB So Cap",
				"loai": loai,
				"nguon": "Khóa đào tạo",
				"ho_ten": r.ho_ten,
				"khoa_dao_tao": self.khoa_dao_tao,
				"ten_khoa": ten_khoa,
				"xet_hoan_thanh": self.name,
				"ngay_duyet_bm28": self.ngay_xet or frappe.utils.nowdate(),
				"gio_tin_chi": r.diem if loai == "C3" else 0,
				"trang_thai": "Chờ phát",
			}).insert(ignore_permissions=True)

	def validate_dieu_kien_cap(self):
		"""QT17: học viên chỉ được phân loại 'Đủ điều kiện cấp' khi đạt cả 4 điều kiện
		(thuộc DS lớp; tham dự ≥80% + thực hành; đạt kiểm tra; hoàn thành học phí)."""
		for i, r in enumerate(self.danh_sach, start=1):
			if (r.ket_luan or "").startswith("Đủ điều kiện cấp"):
				if not (r.dk_thuoc_ds and r.dk_tham_du and r.dk_dat_kiem_tra and r.dk_hoan_phi):
					frappe.throw(
						_("Học viên {0} ('{1}') chưa đạt đủ 4 điều kiện — không thể kết luận 'Đủ điều kiện cấp'.").format(
							i, r.ho_ten or "?"
						)
					)
