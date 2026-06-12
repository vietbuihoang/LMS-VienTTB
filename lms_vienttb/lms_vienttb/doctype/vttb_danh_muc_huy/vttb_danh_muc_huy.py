# Copyright (c) 2026, NIMEC and contributors
import frappe
from frappe import _
from frappe.model.document import Document


class VTTBDanhMucHuy(Document):
	def validate(self):
		"""QT24: chặn tuyệt đối hồ sơ lưu vĩnh viễn (sổ cấp, hồ sơ năng lực...) vào danh mục hủy."""
		for r in self.danh_muc:
			if r.thoi_han == "Vĩnh viễn":
				frappe.throw(_("Hồ sơ '{0}' thuộc nhóm lưu vĩnh viễn — không được đưa vào danh mục hủy.").format(r.ho_so))
