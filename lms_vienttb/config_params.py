# Copyright (c) 2026, NIMEC and contributors
# Tham số hệ thống (tạm). Khi ổn định nên chuyển sang Singles DocType "VTTB Settings".

# ✅ OI-01 ĐÃ GIẢI QUYẾT (12/6/2026): Mã cơ sở đào tạo liên tục của Viện do Viện cung cấp.
MA_DTLT = "0123/BYT-K2ĐT"


def get_ma_dtlt():
	return MA_DTLT


# Khung hoàn phí (QT12, Điều 27) — tham số, cập nhật được khi Quy chế sửa đổi.
HOAN_PHI = {
	"truoc_khai_giang_pct": 100,   # hủy trước khai giảng ≥ 3 NLV
	"duoi_nguong_pct": 70,         # đã học < ngưỡng thời lượng
	"tren_nguong_pct": 0,          # đã học ≥ ngưỡng
	"nguong_thoi_luong": 30,       # % thời lượng
}


# FR-06 tài chính. Production: đặt COMPANY = tên Company của Viện (cấu hình ERPNext).
COMPANY = None  # None → default company của site
ITEM_PHI_DAO_TAO = "Phí đào tạo"  # dịch vụ KCT (không chịu thuế GTGT)

# FR-07 HĐĐT. None → provider mock (dev). Production: dotted-path adapter NCC
# (VNPT/Viettel/MISA) khi có OI-04 — vd "lms_vienttb.hddt_vnpt.phat_hanh".
HDDT_PROVIDER = None


def tinh_muc_hoan(truoc_khai_giang, phan_tram_thoi_luong):
	"""Trả về % hoàn phí theo khung (QT12)."""
	if truoc_khai_giang:
		return HOAN_PHI["truoc_khai_giang_pct"]
	if (phan_tram_thoi_luong or 0) < HOAN_PHI["nguong_thoi_luong"]:
		return HOAN_PHI["duoi_nguong_pct"]
	return HOAN_PHI["tren_nguong_pct"]
