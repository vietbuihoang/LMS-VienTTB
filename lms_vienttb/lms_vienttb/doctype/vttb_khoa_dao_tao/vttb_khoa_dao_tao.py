# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBKhoaDaoTao(Document):
	def validate(self):
		self.validate_chuong_trinh_ban_hanh()
		self.validate_giang_vien_dat_chuan()

	def before_submit(self):
		"""Trước khai giảng (submit): hồ sơ BM03 phải hoàn thiện — có chủ nhiệm lớp,
		giảng viên và dự toán (các trường relax reqd ở bước sinh tự động FR-02)."""
		thieu = []
		if not self.chu_nhiem_lop:
			thieu.append("chủ nhiệm lớp")
		if not self.giang_vien:
			thieu.append("giảng viên (BM10)")
		if not self.du_toan:
			thieu.append("dự toán chi tiết")
		if thieu:
			frappe.throw(_("Chưa hoàn thiện hồ sơ khóa (BM03): thiếu {0}.").format(", ".join(thieu)))
		# Khóa đặt hàng (A6) bắt buộc có hợp đồng trước khai giảng (FR-18/QT31)
		if (self.loai_hinh or "").startswith("A6") and not self.hop_dong:
			frappe.throw(_("Khóa đào tạo theo đặt hàng (A6) phải có hợp đồng trước khi khai giảng."))

	def validate_chuong_trinh_ban_hanh(self):
		"""Chặn cứng: chỉ mở khóa khi chương trình đã ban hành (Điều 13 TT 22/2013).
		Proxy 'Đã ban hành' = chương trình đã submit (docstatus=1) và có Quyết định ban hành.
		"""
		ct = frappe.db.get_value(
			"VTTB Chuong Trinh", self.chuong_trinh,
			["docstatus", "quyet_dinh_ban_hanh"], as_dict=True,
		)
		if not ct or ct.docstatus != 1 or not ct.quyet_dinh_ban_hanh:
			frappe.throw(
				_("Chương trình {0} chưa ở trạng thái 'Đã ban hành' "
				  "(phải được phê duyệt và có Quyết định ban hành).").format(self.chuong_trinh)
			)

	def validate_giang_vien_dat_chuan(self):
		"""Chặn cứng: chỉ giảng viên trạng thái 'Đạt chuẩn' mới gán được vào khóa (FR-04)."""
		for row in self.giang_vien:
			trang_thai = frappe.db.get_value("VTTB Giang Vien", row.giang_vien, "trang_thai")
			if trang_thai != "Đạt chuẩn":
				frappe.throw(
					_("Giảng viên {0} chưa 'Đạt chuẩn' — không thể gán vào khóa đào tạo.").format(
						row.giang_vien
					)
				)
