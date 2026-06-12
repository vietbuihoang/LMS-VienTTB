# Copyright (c) 2026, NIMEC and contributors
# Notification (Bảng 8.3) — thông báo tự động. is_standard → file version-control.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_notifications.run

import frappe


def _make_notification(name, spec):
	if frappe.db.exists("Notification", name):
		frappe.delete_doc("Notification", name, force=1)
	spec.update({"doctype": "Notification", "name": name, "module": "LMS VienTTB",
	             "is_standard": 1, "enabled": 1})
	frappe.get_doc(spec).insert(ignore_permissions=True)
	return name


def run():
	# 1) Xác nhận tiếp nhận đăng ký → gửi email học viên
	_make_notification("VTTB Xac Nhan Dang Ky", {
		"subject": "Đã tiếp nhận đăng ký khóa {{ doc.khoa_dao_tao }} — mã HV {{ doc.ma_hv }}",
		"document_type": "VTTB Dang Ky Hoc Vien",
		"event": "New",
		"channel": "Email",
		"recipients": [{"receiver_by_document_field": "email"}],
		"message": ("<p>Kính gửi {{ doc.ho_ten }},</p>"
		            "<p>Viện Trang thiết bị và Công trình y tế đã tiếp nhận phiếu đăng ký của Ông/Bà "
		            "cho khóa <b>{{ doc.khoa_dao_tao }}</b>. Mã học viên: <b>{{ doc.ma_hv }}</b>.</p>"
		            "<p>Viện sẽ liên hệ xác nhận điều kiện và hướng dẫn nộp phí. Trân trọng.</p>"),
	})

	# 2) Sự cố DLCN nghiêm trọng → báo VT + DPO trong 24 giờ
	_make_notification("VTTB Su Co Nghiem Trong", {
		"subject": "[KHẨN] Sự cố DLCN nghiêm trọng: {{ doc.name }}",
		"document_type": "VTTB Su Co DLCN",
		"event": "Save",
		"channel": "Email",
		"condition": "doc.muc_do == 'Nghiêm trọng'",
		"recipients": [
			{"receiver_by_role": "VTTB Vien Truong"},
			{"receiver_by_role": "VTTB DPO"},
		],
		"message": ("<p><b>Sự cố DLCN/ATTT mức nghiêm trọng</b> vừa được ghi nhận ({{ doc.name }}).</p>"
		            "<p>Loại: {{ doc.loai_su_co }} · Số chủ thể ước tính: {{ doc.so_chu_the }} · "
		            "Dữ liệu nhạy cảm: {% if doc.co_nhay_cam %}Có{% else %}Không{% endif %}.</p>"
		            "<p>Đề nghị xử lý và thực hiện nghĩa vụ thông báo trong 24 giờ (Điều 23 Luật 91/2025).</p>"),
	})

	# 3) Chứng chỉ đã phát → nhắc QLKH công khai
	_make_notification("VTTB Chung Chi Da Phat", {
		"subject": "Chứng chỉ {{ doc.so_hieu }} đã phát — kiểm tra công khai",
		"document_type": "VTTB So Cap",
		"event": "Value Change",
		"value_changed": "trang_thai",
		"channel": "Email",
		"condition": "doc.trang_thai == 'Đã phát'",
		"recipients": [{"receiver_by_role": "VTTB QLKH Manager"}],
		"message": "<p>Chứng chỉ <b>{{ doc.so_hieu }}</b> ({{ doc.ho_ten }}) đã chuyển trạng thái 'Đã phát'. "
		           "Kiểm tra danh sách công khai 4 trường trên website (QT34).</p>",
	})

	frappe.db.commit()
	for n in ["VTTB Xac Nhan Dang Ky", "VTTB Su Co Nghiem Trong", "VTTB Chung Chi Da Phat"]:
		print("NOTIFICATION", n, "=>", bool(frappe.db.exists("Notification", n)))
