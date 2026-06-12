# Copyright (c) 2026, NIMEC and contributors
# Batch hoàn thiện: 9 DocType phụ còn thiếu (BM25/38/39/41/46/47/48 + cung cấp dữ liệu + kho phôi).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase4d.run

import frappe
from lms_vienttb.setup.build_phase1 import _make_doctype, _std_perms


def run():
	# BM25 — Đề kiểm tra (file niêm phong)
	_make_doctype({
		"name": "VTTB De Kiem Tra", "naming_rule": "Expression (old style)", "autoname": "DKT-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "khoa_dao_tao", "label": "Khóa", "fieldtype": "Link", "options": "VTTB Khoa Dao Tao", "reqd": 1, "in_list_view": 1},
			{"fieldname": "hinh_thuc", "label": "Hình thức", "fieldtype": "Select", "options": "Trắc nghiệm\nTự luận\nBảng kiểm thực hành", "reqd": 1, "in_list_view": 1},
			{"fieldname": "ma_de", "label": "Mã đề", "fieldtype": "Data", "in_list_view": 1},
			{"fieldname": "thoi_gian", "label": "Thời gian (phút)", "fieldtype": "Int"},
			{"fieldname": "cm_xac_nhan", "label": "CM duyệt đề thực hành", "fieldtype": "Check"},
			{"fieldname": "sec1", "label": "Ma trận & tệp (hạn chế truy cập)", "fieldtype": "Section Break"},
			{"fieldname": "ma_tran_de", "label": "Ma trận đề – mục tiêu", "fieldtype": "Small Text"},
			{"fieldname": "file_de", "label": "File đề (niêm phong)", "fieldtype": "Attach"},
			{"fieldname": "file_dap_an", "label": "File đáp án (niêm phong)", "fieldtype": "Attach"},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select", "options": "Niêm phong\nĐã mở", "default": "Niêm phong"},
		],
		"permissions": _std_perms(["VTTB CM Expert", "VTTB Chu Nhiem Lop", "VTTB TTDT Manager"]),
	})

	# BM38 — Phiếu kiểm tra hồ sơ (A tự kiểm / B kiểm chéo)
	_make_doctype({
		"name": "VTTB Kiem Tra Ho So", "naming_rule": "Expression (old style)", "autoname": "KTHS-.#####",
		"track_changes": 1,
		"fields": [
			{"fieldname": "ho_so_lop", "label": "Hồ sơ lớp", "fieldtype": "Link", "options": "VTTB Ho So Lop", "reqd": 1, "in_list_view": 1},
			{"fieldname": "phan", "label": "Phần", "fieldtype": "Select", "options": "A - Tự kiểm\nB - Kiểm chéo", "reqd": 1, "in_list_view": 1},
			{"fieldname": "nguoi_kiem", "label": "Người kiểm", "fieldtype": "Link", "options": "User"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "ket_luan", "label": "Kết luận", "fieldtype": "Select", "options": "Đạt\nCần bổ sung", "in_list_view": 1},
			{"fieldname": "sec1", "label": "Đối chiếu (5 nội dung BM38)", "fieldtype": "Section Break"},
			{"fieldname": "doi_chieu", "label": "Kết quả đối chiếu", "fieldtype": "Small Text", "description": "Chuỗi BM18-23-27-28-30; thu-hóa đơn; chữ ký; DLCN; thời hạn"},
			{"fieldname": "danh_muc_bo_sung", "label": "Danh mục cần bổ sung + hạn", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB Chu Nhiem Lop"]),
	})

	# BM39 — Danh mục hủy (child) — chặn nhóm vĩnh viễn
	_make_doctype({
		"name": "VTTB Huy Item", "istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "ho_so", "label": "Hồ sơ", "fieldtype": "Data", "reqd": 1, "in_list_view": 1, "columns": 4},
			{"fieldname": "nhom", "label": "Nhóm hồ sơ", "fieldtype": "Data", "in_list_view": 1, "columns": 3},
			{"fieldname": "thoi_han", "label": "Thời hạn lưu", "fieldtype": "Select", "options": "5 năm\n10 năm\n20 năm\nVĩnh viễn", "in_list_view": 1, "columns": 2},
			{"fieldname": "het_han_ngay", "label": "Hết hạn", "fieldtype": "Date", "columns": 2},
		],
		"permissions": [],
	})
	_make_doctype({
		"name": "VTTB Danh Muc Huy", "naming_rule": "Expression", "autoname": "format:DMH-{nam}", "is_submittable": 1, "track_changes": 1,
		"fields": [
			{"fieldname": "nam", "label": "Năm", "fieldtype": "Int", "reqd": 1, "in_list_view": 1},
			{"fieldname": "danh_muc", "label": "Danh mục đề nghị hủy", "fieldtype": "Table", "options": "VTTB Huy Item", "reqd": 1},
			{"fieldname": "hoi_dong", "label": "Hội đồng xác định giá trị", "fieldtype": "Small Text"},
			{"fieldname": "vt_duyet", "label": "VT duyệt", "fieldtype": "Check"},
			{"fieldname": "bien_ban", "label": "Biên bản hủy", "fieldtype": "Attach"},
		],
		"permissions": _std_perms(["VTTB HCTH Van Thu", "VTTB QLKH Manager", "VTTB Vien Truong"]),
	})

	# BM41 — Thông báo xử lý DLCN (phiên bản)
	_make_doctype({
		"name": "VTTB Thong Bao DLCN", "naming_rule": "By fieldname", "autoname": "field:phien_ban", "track_changes": 1,
		"fields": [
			{"fieldname": "phien_ban", "label": "Phiên bản", "fieldtype": "Data", "reqd": 1, "unique": 1, "in_list_view": 1},
			{"fieldname": "ngay_hieu_luc", "label": "Ngày hiệu lực", "fieldtype": "Date", "in_list_view": 1},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select", "options": "Hiệu lực\nHết hiệu lực", "default": "Hiệu lực", "in_list_view": 1},
			{"fieldname": "noi_dung", "label": "Nội dung (9 mục)", "fieldtype": "Text Editor"},
		],
		"permissions": _std_perms(["VTTB DPO", "VTTB QLKH Manager"]),
	})

	# QT26 — Cung cấp dữ liệu cho bên thứ ba (5 thành phần) — cấm yêu cầu miệng
	_make_doctype({
		"name": "VTTB Cung Cap Du Lieu", "naming_rule": "Expression (old style)", "autoname": "CCDL-.#####", "is_submittable": 1, "track_changes": 1,
		"fields": [
			{"fieldname": "ben_yeu_cau", "label": "Bên yêu cầu", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "can_cu", "label": "Căn cứ", "fieldtype": "Select", "reqd": 1, "in_list_view": 1,
			 "options": "Cơ quan nhà nước có thẩm quyền\nĐVC hỏi kết quả HV mình cử\nBên khác (cần đồng ý HV)\nChuyển ra nước ngoài"},
			{"fieldname": "van_ban_yeu_cau", "label": "Văn bản yêu cầu (đính kèm)", "fieldtype": "Attach", "reqd": 1, "description": "Bắt buộc — cấm cung cấp theo yêu cầu miệng"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "pham_vi", "label": "Phạm vi cung cấp (tối thiểu)", "fieldtype": "Small Text"},
			{"fieldname": "vt_duyet", "label": "VT duyệt phạm vi", "fieldtype": "Check"},
			{"fieldname": "kenh_cung_cap", "label": "Kênh cung cấp (bảo mật)", "fieldtype": "Data"},
		],
		"permissions": _std_perms(["VTTB DPO", "VTTB QLKH Manager", "VTTB Vien Truong"]),
	})

	# BM46 — Kiểm tra nội bộ (child phát hiện)
	_make_doctype({
		"name": "VTTB Phat Hien", "istable": 1, "editable_grid": 1,
		"fields": [
			{"fieldname": "noi_dung", "label": "Phát hiện", "fieldtype": "Small Text", "reqd": 1, "in_list_view": 1},
			{"fieldname": "muc_do", "label": "Mức độ", "fieldtype": "Select", "options": "Thấp\nTrung bình\nCao\nNghiêm trọng", "in_list_view": 1, "columns": 2},
			{"fieldname": "kien_nghi", "label": "Kiến nghị", "fieldtype": "Small Text"},
			{"fieldname": "dau_moi", "label": "Đầu mối", "fieldtype": "Link", "options": "User", "columns": 2},
			{"fieldname": "han", "label": "Hạn", "fieldtype": "Date", "columns": 1},
			{"fieldname": "da_dong", "label": "Đã đóng", "fieldtype": "Check", "in_list_view": 1, "columns": 1},
		],
		"permissions": [],
	})
	_make_doctype({
		"name": "VTTB Kiem Tra Noi Bo", "naming_rule": "Expression (old style)", "autoname": "KTNB-.#####", "is_submittable": 1, "track_changes": 1,
		"fields": [
			{"fieldname": "ky", "label": "Kỳ kiểm tra", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "pham_vi", "label": "Phạm vi (mẫu khóa)", "fieldtype": "Small Text"},
			{"fieldname": "phat_hien", "label": "Phát hiện", "fieldtype": "Table", "options": "VTTB Phat Hien"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB Vien Truong"]),
	})

	# BM47 — Sổ theo dõi văn bản pháp lý
	_make_doctype({
		"name": "VTTB Van Ban PL", "naming_rule": "By fieldname", "autoname": "field:so_hieu_vb", "track_changes": 1,
		"fields": [
			{"fieldname": "so_hieu_vb", "label": "Số hiệu văn bản", "fieldtype": "Data", "reqd": 1, "unique": 1, "in_list_view": 1},
			{"fieldname": "ten_vb", "label": "Tên văn bản", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "nhom", "label": "Nhóm (9 nhóm)", "fieldtype": "Select", "in_list_view": 1,
			 "options": "Giáo dục-GDNN\nY tế-ĐTLT\nGiá-học phí\nHóa đơn-thuế-kế toán\nVăn thư-lưu trữ\nDLCN-ATTT\nĐơn vị sự nghiệp\nChuyên ngành TBYT\nNội bộ Viện"},
			{"fieldname": "col1", "fieldtype": "Column Break"},
			{"fieldname": "tinh_trang", "label": "Tình trạng hiệu lực", "fieldtype": "Select", "options": "Còn hiệu lực\nHết hiệu lực\nSửa đổi/bổ sung", "default": "Còn hiệu lực"},
			{"fieldname": "ky_ra_soat", "label": "Kỳ rà soát gần nhất", "fieldtype": "Data"},
			{"fieldname": "tac_dong", "label": "Tác động (điều/QT/BM)", "fieldtype": "Small Text"},
		],
		"permissions": _std_perms(["VTTB QLKH Manager"]),
	})

	# BM48 — Đề xuất cập nhật chính sách
	_make_doctype({
		"name": "VTTB De Xuat Cap Nhat", "naming_rule": "Expression (old style)", "autoname": "DXCN-.#####", "track_changes": 1,
		"fields": [
			{"fieldname": "don_vi", "label": "Đơn vị đề xuất", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
			{"fieldname": "van_ban_lien_quan", "label": "Văn bản liên quan", "fieldtype": "Link", "options": "VTTB Van Ban PL"},
			{"fieldname": "muc_khan", "label": "Mức khẩn", "fieldtype": "Select", "options": "Thường\nKhẩn", "default": "Thường", "in_list_view": 1},
			{"fieldname": "trang_thai", "label": "Trạng thái", "fieldtype": "Select", "options": "Mở\nĐã xử lý", "default": "Mở", "in_list_view": 1},
			{"fieldname": "noi_dung", "label": "Nội dung đề xuất", "fieldtype": "Small Text", "reqd": 1},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB CM Expert", "VTTB TCKT Ke Toan", "VTTB HCTH Van Thu"]),
	})

	# Quản lý phôi chứng chỉ (kho phôi)
	_make_doctype({
		"name": "VTTB Quan Ly Phoi", "naming_rule": "Expression", "autoname": "format:PHOI-{nam}-{loai_phoi}", "track_changes": 1,
		"fields": [
			{"fieldname": "nam", "label": "Năm", "fieldtype": "Int", "reqd": 1, "in_list_view": 1},
			{"fieldname": "loai_phoi", "label": "Loại phôi", "fieldtype": "Select", "options": "C1\nC2\nC3\nC4\nC5", "reqd": 1, "in_list_view": 1},
			{"fieldname": "so_nhap", "label": "Nhập", "fieldtype": "Int", "in_list_view": 1},
			{"fieldname": "so_xuat", "label": "Xuất", "fieldtype": "Int", "in_list_view": 1},
			{"fieldname": "so_huy", "label": "Hủy", "fieldtype": "Int"},
			{"fieldname": "ton", "label": "Tồn", "fieldtype": "Int", "read_only": 1},
		],
		"permissions": _std_perms(["VTTB QLKH Manager", "VTTB HCTH Van Thu"]),
	})

	frappe.db.commit()
	for dt in ["VTTB De Kiem Tra", "VTTB Kiem Tra Ho So", "VTTB Danh Muc Huy", "VTTB Thong Bao DLCN",
	           "VTTB Cung Cap Du Lieu", "VTTB Kiem Tra Noi Bo", "VTTB Van Ban PL", "VTTB De Xuat Cap Nhat",
	           "VTTB Quan Ly Phoi"]:
		print("DOCTYPE", dt, "=>", bool(frappe.db.exists("DocType", dt)))
