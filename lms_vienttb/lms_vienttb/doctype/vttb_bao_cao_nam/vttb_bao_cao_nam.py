# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class VTTBBaoCaoNam(Document):
	@frappe.whitelist()
	def tong_hop(self):
		"""BM45/QT27: tự tổng hợp số liệu năm từ sổ cấp & khóa đào tạo."""
		nam = self.nam
		self.tong_cc = frappe.db.count("VTTB So Cap", {"nam": nam})
		self.tong_c1 = frappe.db.count("VTTB So Cap", {"nam": nam, "loai": "C1"})
		self.tong_c2_c3 = frappe.db.count("VTTB So Cap", {"nam": nam, "loai": ["in", ["C2", "C3"]]})
		self.tong_c4 = frappe.db.count("VTTB So Cap", {"nam": nam, "loai": "C4"})
		self.tong_thu_hoi = frappe.db.count("VTTB So Cap", {"nam": nam, "trang_thai": "Đã thu hồi"})
		self.tong_so_khoa = frappe.db.count(
			"VTTB Khoa Dao Tao", {"tu_ngay": ["between", ["{0}-01-01".format(nam), "{0}-12-31".format(nam)]]}
		)
		return {"tong_cc": self.tong_cc, "tong_so_khoa": self.tong_so_khoa}
