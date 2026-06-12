# Copyright (c) 2026, NIMEC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class VTTBThuHoi(Document):
	def on_submit(self):
		"""QT20/§8.4: thu hồi → cập nhật sổ cấp 'Đã thu hồi' (gỡ công khai, trang xác thực
		trả 'đã thu hồi'). Sổ cấp bất biến nhưng trạng thái hiệu lực được cập nhật có vết."""
		if self.so_cap:
			frappe.db.set_value("VTTB So Cap", self.so_cap, "trang_thai", "Đã thu hồi")

	def on_cancel(self):
		# Hủy quyết định thu hồi → khôi phục trạng thái phát
		if self.so_cap:
			frappe.db.set_value("VTTB So Cap", self.so_cap, "trang_thai", "Đã phát")
