# Copyright (c) 2026, NIMEC and contributors
# Báo cáo (Report) + Notification bổ sung (nhóm A).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_extras.run

import frappe


def _make_query_report(name, ref_doctype, query):
	if frappe.db.exists("Report", name):
		frappe.delete_doc("Report", name, force=1)
	frappe.get_doc({
		"doctype": "Report", "report_name": name, "ref_doctype": ref_doctype,
		"report_type": "Query Report", "is_standard": "Yes", "module": "LMS VienTTB",
		"query": query, "disabled": 0,
	}).insert(ignore_permissions=True)
	return name


def _reports():
	# BM30 — Sổ cấp chứng chỉ/GCN theo năm
	_make_query_report("BM30 So Cap", "VTTB So Cap", (
		"SELECT so_hieu AS \"Số hiệu:Data:140\", so_vao_so AS \"Số vào sổ:Int:90\", "
		"nam AS \"Năm:Int:70\", loai AS \"Loại:Data:60\", ho_ten AS \"Họ tên:Data:180\", "
		"don_vi AS \"Đơn vị:Data:200\", ten_khoa AS \"Khóa:Data:220\", "
		"trang_thai AS \"Trạng thái:Data:120\" "
		"FROM `tabVTTB So Cap` ORDER BY nam DESC, so_vao_so"
	))
	# Tồn đọng: sổ cấp chưa phát (đồng hồ 15 NLV — sắp theo ngày duyệt cũ nhất)
	_make_query_report("Ton Dong Chung Chi", "VTTB So Cap", (
		"SELECT so_hieu AS \"Số hiệu:Data:140\", ho_ten AS \"Họ tên:Data:180\", "
		"ngay_duyet_bm28 AS \"Ngày duyệt BM28:Date:120\", trang_thai AS \"Trạng thái:Data:140\", "
		"DATEDIFF(CURDATE(), ngay_duyet_bm28) AS \"Số ngày từ duyệt:Int:120\" "
		"FROM `tabVTTB So Cap` "
		"WHERE trang_thai IN ('Chờ phát','In - soát kép','Đã ký đóng dấu') AND ngay_duyet_bm28 IS NOT NULL "
		"ORDER BY ngay_duyet_bm28"
	))


def _notifications():
	from lms_vienttb.setup.build_notifications import _make_notification
	# Nhắc nộp phí khi học viên Đủ điều kiện
	_make_notification("VTTB Nhac Nop Phi", {
		"subject": "Thông báo nộp học phí — khóa {{ doc.khoa_dao_tao }}",
		"document_type": "VTTB Dang Ky Hoc Vien",
		"event": "Value Change",
		"value_changed": "trang_thai",
		"channel": "Email",
		"condition": "doc.trang_thai == 'Đủ điều kiện'",
		"recipients": [{"receiver_by_document_field": "email"}],
		"message": ("<p>Kính gửi {{ doc.ho_ten }},</p>"
		            "<p>Ông/Bà đủ điều kiện tham dự khóa <b>{{ doc.khoa_dao_tao }}</b>. "
		            "Đề nghị hoàn tất học phí theo thông báo tuyển sinh; nội dung chuyển khoản: "
		            "<b>{{ doc.khoa_dao_tao }}_{{ doc.ho_ten }}_{{ doc.sdt }}</b>.</p>"
		            "<p>Mã học viên: {{ doc.ma_hv }}. Trân trọng.</p>"),
	})


def run():
	_reports()
	_notifications()
	frappe.db.commit()
	for r in ["BM30 So Cap", "Ton Dong Chung Chi"]:
		print("REPORT", r, "=>", bool(frappe.db.exists("Report", r)))
	print("NOTIFICATION VTTB Nhac Nop Phi =>", bool(frappe.db.exists("Notification", "VTTB Nhac Nop Phi")))
