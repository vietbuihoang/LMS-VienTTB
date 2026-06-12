# Copyright (c) 2026, NIMEC and contributors
# Tham số hệ thống (tạm). Khi ổn định nên chuyển sang Singles DocType "VTTB Settings".

# ⛔ OI-01: Mã cơ sở đào tạo liên tục của Viện (QĐ 492/QĐ-BYT) — chờ Viện cung cấp.
# Giá trị tạm "0000" để hệ thống vận hành; PHẢI cập nhật trước khi cấp chứng chỉ thật (UAT FR-12).
MA_DTLT_TAM = "0000"


def get_ma_dtlt():
	return MA_DTLT_TAM


# Khung hoàn phí (QT12, Điều 27) — tham số, cập nhật được khi Quy chế sửa đổi.
HOAN_PHI = {
	"truoc_khai_giang_pct": 100,   # hủy trước khai giảng ≥ 3 NLV
	"duoi_nguong_pct": 70,         # đã học < ngưỡng thời lượng
	"tren_nguong_pct": 0,          # đã học ≥ ngưỡng
	"nguong_thoi_luong": 30,       # % thời lượng
}


def tinh_muc_hoan(truoc_khai_giang, phan_tram_thoi_luong):
	"""Trả về % hoàn phí theo khung (QT12)."""
	if truoc_khai_giang:
		return HOAN_PHI["truoc_khai_giang_pct"]
	if (phan_tram_thoi_luong or 0) < HOAN_PHI["nguong_thoi_luong"]:
		return HOAN_PHI["duoi_nguong_pct"]
	return HOAN_PHI["tren_nguong_pct"]
