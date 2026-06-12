# Copyright (c) 2026, NIMEC and contributors
# Tham số hệ thống (tạm). Khi ổn định nên chuyển sang Singles DocType "VTTB Settings".

# ⛔ OI-01: Mã cơ sở đào tạo liên tục của Viện (QĐ 492/QĐ-BYT) — chờ Viện cung cấp.
# Giá trị tạm "0000" để hệ thống vận hành; PHẢI cập nhật trước khi cấp chứng chỉ thật (UAT FR-12).
MA_DTLT_TAM = "0000"


def get_ma_dtlt():
	return MA_DTLT_TAM
