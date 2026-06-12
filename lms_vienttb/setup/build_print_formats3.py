# Copyright (c) 2026, NIMEC and contributors
# Print Format bổ sung: BM13 (thông báo tuyển sinh), BM35 (quyết toán khóa).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_print_formats3.run

import frappe
from lms_vienttb.setup.build_print_formats import _make_pf
from lms_vienttb.setup.build_print_formats2 import _HEAD

BM13_HTML = _HEAD + """
  <div class="title">THÔNG BÁO TUYỂN SINH</div>
  <div style="text-align:center; font-style:italic">
    Số: {{ doc.so_van_ban or "....." }}/TB-VTTBCTYT
    {% if doc.ngay_phat_hanh %} &middot; {{ frappe.utils.formatdate(doc.ngay_phat_hanh) }}{% endif %}
  </div>
  <div style="margin-top:0.4cm">{{ doc.noi_dung_12_muc or "" }}</div>
  <div style="margin-top:0.3cm"><b>Hạn đăng ký:</b> {{ frappe.utils.formatdate(doc.han_dang_ky) if doc.han_dang_ky else "........" }}</div>
  <div class="sign"><div class="b">VIỆN TRƯỞNG</div><div style="height:2.2cm"></div></div>
  <div class="bmfoot">BM13 &ndash; Phiên bản 1.0 &ndash; Hiệu lực 11/6/2026</div>
</div>
"""

BM35_HTML = _HEAD + """
  <div class="title">QUYẾT TOÁN KHÓA ĐÀO TẠO</div>
  <div style="text-align:center; font-style:italic">
    Khóa: {{ frappe.db.get_value("VTTB Khoa Dao Tao", doc.khoa_dao_tao, "ten_khoa") or doc.khoa_dao_tao }}
  </div>
  <table class="t" style="width:70%; margin:0.4cm auto">
    <tr><td>Tổng doanh thu</td><td style="text-align:right">{{ "{:,.0f}".format(doc.tong_doanh_thu) if doc.tong_doanh_thu else 0 }} đ</td></tr>
    <tr><td>Tổng chi</td><td style="text-align:right">{{ "{:,.0f}".format(doc.tong_chi) if doc.tong_chi else 0 }} đ</td></tr>
    <tr><td><b>Chênh lệch thu - chi</b></td><td style="text-align:right"><b>{{ "{:,.0f}".format(doc.chenh_lech) if doc.chenh_lech else 0 }} đ</b></td></tr>
  </table>
  <div><b>Kiểm soát:</b>
    100% khoản thu có hóa đơn: {{ "Đạt" if doc.ck_hoa_don_du else "Chưa" }} &middot;
    Hoàn ứng đủ: {{ "Đạt" if doc.ck_hoan_ung else "Chưa" }} &middot;
    Không chi ngoài dự toán: {{ "Đạt" if doc.ck_khong_chi_ngoai else "Chưa" }}
  </div>
  {% if doc.ghi_chu %}<div style="margin-top:0.2cm"><b>Giải trình:</b> {{ doc.ghi_chu }}</div>{% endif %}
  <div style="margin-top:0.6cm; display:flex; justify-content:space-around; text-align:center">
    <div><div class="b">KẾ TOÁN TRƯỞNG</div><div style="height:2cm"></div></div>
    <div><div class="b">VIỆN TRƯỞNG</div><div style="height:2cm"></div></div>
  </div>
  <div class="bmfoot">BM35 &ndash; Phiên bản 1.0 &ndash; Hiệu lực 11/6/2026</div>
</div>
"""


def run():
	print("PF:", _make_pf("BM13 Thong Bao Tuyen Sinh", "VTTB Thong Bao Tuyen Sinh", BM13_HTML))
	print("PF:", _make_pf("BM35 Quyet Toan Khoa", "VTTB Quyet Toan Khoa", BM35_HTML))
	frappe.db.commit()
