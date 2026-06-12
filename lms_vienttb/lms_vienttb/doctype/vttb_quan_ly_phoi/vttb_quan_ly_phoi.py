# Copyright (c) 2026, NIMEC and contributors
from frappe.model.document import Document


class VTTBQuanLyPhoi(Document):
	def validate(self):
		self.ton = (self.so_nhap or 0) - (self.so_xuat or 0) - (self.so_huy or 0)
