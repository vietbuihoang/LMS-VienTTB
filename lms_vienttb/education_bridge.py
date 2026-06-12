# Copyright (c) 2026, NIMEC and contributors
# FR-05 (QT09): chốt danh sách lớp → tạo Student (Education, tự sinh Customer) + Student Group.
# Cầu nối VTTB ↔ Education để phục vụ điểm danh (FR-10) và đánh giá (FR-11).

import frappe


def ensure_academic_year():
	name = "2026-2027"
	if not frappe.db.exists("Academic Year", name):
		frappe.get_doc({
			"doctype": "Academic Year", "academic_year_name": name,
			"year_start_date": "2026-01-01", "year_end_date": "2027-12-31",
		}).insert(ignore_permissions=True)
	return name


def ensure_student(dk):
	"""Tạo/lấy Student (Education) từ đăng ký; link ngược về đăng ký. Student tự sinh Customer."""
	if dk.student and frappe.db.exists("Student", dk.student):
		return dk.student
	email = dk.email or "{0}@hocvien.local".format(dk.ma_hv)
	existing = frappe.db.get_value("Student", {"student_email_id": email}, "name")
	if existing:
		dk.db_set("student", existing)
		return existing
	parts = (dk.ho_ten or "").strip().rsplit(" ", 1)
	first = parts[0] if parts else dk.ho_ten
	last = parts[1] if len(parts) > 1 else ""
	s = frappe.get_doc({
		"doctype": "Student", "first_name": first, "last_name": last, "student_email_id": email,
	}).insert(ignore_permissions=True)
	dk.db_set("student", s.name)
	return s.name


def ensure_student_group(khoa, ten_khoa, students):
	existing = frappe.db.get_value("Student Group", {"student_group_name": ten_khoa}, "name")
	if existing:
		sg = frappe.get_doc("Student Group", existing)
	else:
		sg = frappe.get_doc({
			"doctype": "Student Group", "student_group_name": ten_khoa,
			"group_based_on": "Activity", "academic_year": ensure_academic_year(),
		})
	co_san = {r.student for r in sg.students}
	for st in students:
		if st not in co_san:
			sg.append("students", {"student": st, "active": 1})
	sg.save(ignore_permissions=True)
	frappe.db.set_value("VTTB Khoa Dao Tao", khoa, "student_group", sg.name)
	return sg.name


NGUONG_THAM_DU = 80  # % tối thiểu để dự kiểm tra (vắng ≤ 20%) — QT15


@frappe.whitelist()
def tong_hop_diem_danh(student_group):
	"""FR-10/QT15: cộng dồn tỷ lệ tham dự từng học viên (theo số tiết); cờ vắng > 20%.
	Trả {student: {ty_le, du_dieu_kien_du_kiem_tra}}."""
	rows = frappe.get_all(
		"Student Attendance",
		filters={"student_group": student_group, "docstatus": ["<", 2]},
		fields=["student", "status", "vttb_so_tiet"],
	)
	agg = {}
	for r in rows:
		a = agg.setdefault(r.student, {"tong": 0, "co_mat": 0})
		tiet = r.vttb_so_tiet or 1
		a["tong"] += tiet
		if r.status == "Present":
			a["co_mat"] += tiet
	out = {}
	for st, a in agg.items():
		ty_le = round(a["co_mat"] / a["tong"] * 100, 1) if a["tong"] else 0
		out[st] = {"ty_le": ty_le, "du_dieu_kien_du_kiem_tra": ty_le >= NGUONG_THAM_DU}
	return out


@frappe.whitelist()
def chot_danh_sach_lop(khoa):
	"""QT09/BM18: với học viên 'Đủ điều kiện' → tạo Student + đưa vào Student Group của khóa."""
	dks = frappe.get_all("VTTB Dang Ky Hoc Vien",
	                     filters={"khoa_dao_tao": khoa, "trang_thai": "Đủ điều kiện"}, pluck="name")
	students = []
	for name in dks:
		dk = frappe.get_doc("VTTB Dang Ky Hoc Vien", name)
		students.append(ensure_student(dk))
	ten_khoa = frappe.db.get_value("VTTB Khoa Dao Tao", khoa, "ten_khoa") or khoa
	sg = ensure_student_group(khoa, ten_khoa, students) if students else None
	return {"students": students, "student_group": sg}
