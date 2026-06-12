# Copyright (c) 2026, NIMEC and contributors
# FR-19/QT34: trang xác thực chứng chỉ công khai (không cần đăng nhập).

import frappe
from lms_vienttb.api import xac_thuc_chung_chi


def get_context(context):
	context.no_cache = 1
	so_hieu = (frappe.form_dict.get("so_hieu") or "").strip()
	context.so_hieu = so_hieu
	context.ket_qua = xac_thuc_chung_chi(so_hieu) if so_hieu else None
	return context
