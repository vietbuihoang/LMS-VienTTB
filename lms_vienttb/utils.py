# Copyright (c) 2026, NIMEC and contributors
# Tiện ích thời hạn (NLV) + scheduler "đồng hồ" các mốc của Bộ chính sách (Bảng 8.2).

import frappe
from frappe import _
from frappe.utils import getdate, add_days, nowdate

# Đồng hồ cấp chứng chỉ: 15 NLV từ ngày duyệt BM28 (QT18); cảnh báo từ NLV thứ 10.
HAN_CAP_CHUNG_CHI_NLV = 15
CANH_BAO_CC_NLV = 10
TRANG_THAI_CC_CHUA_PHAT = ["Chờ phát", "In - soát kép", "Đã ký đóng dấu"]


def so_ngay_lam_viec(tu_ngay, den_ngay):
	"""Đếm số ngày làm việc (loại T7, CN) trong khoảng (tu_ngay, den_ngay], không tính ngày đầu."""
	tu, den = getdate(tu_ngay), getdate(den_ngay)
	if den <= tu:
		return 0
	count, d = 0, tu
	while d < den:
		d = add_days(d, 1)
		if d.weekday() < 5:  # 0=T2 .. 4=T6
			count += 1
	return count


def danh_sach_cc_qua_han(den_ngay=None):
	"""Trả về sổ cấp chưa phát đã quá 15 NLV kể từ ngày duyệt BM28 (để escalate)."""
	den = den_ngay or nowdate()
	rows = frappe.get_all(
		"VTTB So Cap",
		filters={"trang_thai": ["in", TRANG_THAI_CC_CHUA_PHAT], "ngay_duyet_bm28": ["is", "set"]},
		fields=["name", "ho_ten", "ngay_duyet_bm28", "trang_thai"],
	)
	qua_han = []
	for r in rows:
		if so_ngay_lam_viec(r.ngay_duyet_bm28, den) > HAN_CAP_CHUNG_CHI_NLV:
			qua_han.append(r)
	return qua_han


def dong_ho_cap_chung_chi():
	"""Scheduler hằng ngày (Bảng 8.2): cảnh báo/escalate sổ cấp chưa phát quá hạn 15 NLV."""
	qua_han = danh_sach_cc_qua_han()
	if not qua_han:
		return
	for r in qua_han:
		frappe.logger("lms_vienttb").warning(
			"Chứng chỉ {0} ({1}) quá hạn 15 NLV chưa phát — escalate QLKH/VT".format(r.name, r.ho_ten)
		)
	# Thông báo cho vai trò quản lý (Notification thực tế cấu hình ở Bảng 8.3)
	return len(qua_han)
