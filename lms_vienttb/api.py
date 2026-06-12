# Copyright (c) 2026, NIMEC and contributors
# API công khai (FR-12/FR-19): xác thực chứng chỉ theo số hiệu.

import frappe


@frappe.whitelist(allow_guest=True)
def xac_thuc_chung_chi(so_hieu):
	"""Trang xác thực công khai: nhập số hiệu → trả 4 trường công khai + trạng thái hiệu lực.
	Lọc DLCN: chỉ trả họ tên, đơn vị, tên khóa, số hiệu (KHÔNG lộ ngày sinh, CCCD...)."""
	sc = frappe.db.get_value(
		"VTTB So Cap", {"so_hieu": so_hieu},
		["ho_ten", "don_vi", "ten_khoa", "so_hieu", "trang_thai"], as_dict=True,
	)
	if not sc:
		return {"found": False}
	hieu_luc = "Đã thu hồi" if sc.trang_thai == "Đã thu hồi" else "Còn hiệu lực"
	return {
		"found": True,
		"ho_ten": sc.ho_ten,
		"don_vi": sc.don_vi,
		"ten_khoa": sc.ten_khoa,
		"so_hieu": sc.so_hieu,
		"hieu_luc": hieu_luc,
	}
