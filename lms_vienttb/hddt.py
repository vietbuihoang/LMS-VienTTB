# Copyright (c) 2026, NIMEC and contributors
# FR-07/QT11: tích hợp hóa đơn điện tử — ĐỘC LẬP NHÀ CUNG CẤP.
# Dev dùng provider mock; production cắm adapter NCC (VNPT/Viettel/MISA) qua
# config_params.HDDT_PROVIDER khi có OI-04 (tài khoản sandbox).

import json
import frappe
from lms_vienttb.config_params import HDDT_PROVIDER


def _mock_provider(payload):
	"""Provider giả lập — trả số hóa đơn + mã CQT tất định để dev/test.
	Thay bằng adapter thật khi có OI-04 (đẩy API NCC, nhận số HĐ/mã CQT/link)."""
	stamp = "".join(c for c in payload["invoice"] if c.isalnum())[-6:].upper()
	return {"status": "success", "so_hoa_don": "HD" + stamp, "ma_cqt": "M" + stamp}


def _get_provider():
	if HDDT_PROVIDER:
		return frappe.get_attr(HDDT_PROVIDER)
	return _mock_provider


def phat_hanh_hddt(sales_invoice):
	"""Phát hành HĐĐT cho Sales Invoice (KCT). Idempotent. Ghi VTTB HDDT Log + cập nhật SI."""
	si = frappe.get_doc("Sales Invoice", sales_invoice)
	if si.get("vttb_hddt_so_hoa_don"):
		return si.vttb_hddt_so_hoa_don

	payload = {"invoice": si.name, "customer": si.customer, "total": si.grand_total, "thue": "KCT"}
	log = frappe.get_doc({
		"doctype": "VTTB HDDT Log", "sales_invoice": si.name, "thao_tac": "Phát hành",
		"trang_thai": "Đang gửi", "request": json.dumps(payload, ensure_ascii=False),
	}).insert(ignore_permissions=True)

	try:
		res = _get_provider()(payload)
		if res.get("status") != "success":
			raise frappe.ValidationError(res.get("message") or "Lỗi phát hành HĐĐT")
		log.db_set("trang_thai", "Thành công")
		log.db_set("so_hoa_don", res["so_hoa_don"])
		log.db_set("ma_cqt", res.get("ma_cqt"))
		log.db_set("response", json.dumps(res, ensure_ascii=False))
		si.db_set("vttb_hddt_so_hoa_don", res["so_hoa_don"])
		si.db_set("vttb_hddt_trang_thai", "Đã phát hành")
		return res["so_hoa_don"]
	except Exception as e:
		log.db_set("trang_thai", "Lỗi")
		log.db_set("response", str(e)[:500])
		raise
