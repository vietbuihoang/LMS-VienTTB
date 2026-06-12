# Copyright (c) 2026, NIMEC and contributors
# FR-20/QT37: cầu nối e-learning Frappe LMS ↔ VTTB.
# - LMS Quiz Submission → đồng bộ điểm về đăng ký học viên.
# (Live Class → Student Attendance: cron LMS có sẵn; bổ sung khi có nội dung khóa.)

import frappe

NGUONG_DAT_QUIZ = 50  # % đạt (thang 100) — QT16: điểm 5,0/10


def tim_dang_ky_theo_email(email, khoa=None):
	"""Khớp tài khoản LMS (email) ↔ đăng ký học viên VTTB."""
	if not email:
		return None
	filters = {"email": email}
	if khoa:
		filters["khoa_dao_tao"] = khoa
	return frappe.db.get_value("VTTB Dang Ky Hoc Vien", filters, "name")


def dong_bo_quiz(doc, method=None):
	"""doc_event LMS Quiz Submission → ghi điểm về đăng ký học viên tương ứng (QT37).
	member của LMS là email tài khoản (định danh duy nhất học viên)."""
	email = doc.get("member")
	dk = tim_dang_ky_theo_email(email)
	if not dk:
		return
	pct = doc.get("percentage") or 0
	frappe.db.set_value("VTTB Dang Ky Hoc Vien", dk, "diem_kiem_tra", pct)
	return {"dang_ky": dk, "diem": pct, "dat": pct >= NGUONG_DAT_QUIZ}
