# Copyright (c) 2026, NIMEC and contributors
# Print Format bổ sung: BM28 (danh sách đủ điều kiện cấp), BM02 (kế hoạch năm).
# Chạy: bench --site <site> execute lms_vienttb.setup.build_print_formats2.run

import frappe
from lms_vienttb.setup.build_print_formats import _make_pf

_HEAD = """
<style>
  .vttb-doc { font-family: "Times New Roman", serif; font-size: 13pt; color: #000; }
  .vttb-doc .head { display: flex; justify-content: space-between; text-align: center; }
  .vttb-doc .head .col { width: 48%; }
  .vttb-doc .b { font-weight: bold; }
  .vttb-doc .uline { border-bottom: 1px solid #000; width: 60%; margin: 2px auto; }
  .vttb-doc .title { text-align: center; font-weight: bold; font-size: 15pt; margin: 0.5cm 0 0.1cm; }
  .vttb-doc table.t { width: 100%; border-collapse: collapse; margin-top: 0.3cm; font-size: 12pt; }
  .vttb-doc table.t th, .vttb-doc table.t td { border: 1px solid #000; padding: 3px 5px; }
  .vttb-doc table.t th { background: #eef; text-align: center; }
  .vttb-doc .sign { float: right; text-align: center; width: 7cm; margin-top: 0.4cm; }
  .vttb-doc .bmfoot { clear: both; font-size: 8pt; color: #777; font-style: italic; margin-top: 0.8cm; }
</style>
<div class="vttb-doc">
  <div class="head">
    <div class="col"><div class="b">BỘ Y TẾ</div><div class="b">VIỆN TTB VÀ CÔNG TRÌNH Y TẾ</div><div class="uline"></div></div>
    <div class="col"><div class="b">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div><div class="b">Độc lập - Tự do - Hạnh phúc</div><div class="uline"></div></div>
  </div>
"""

BM28_HTML = _HEAD + """
  <div class="title">DANH SÁCH HỌC VIÊN ĐỦ ĐIỀU KIỆN CẤP CHỨNG CHỈ</div>
  <div style="text-align:center; font-style:italic">Khóa: {{ frappe.db.get_value("VTTB Khoa Dao Tao", doc.khoa_dao_tao, "ten_khoa") or doc.khoa_dao_tao }}</div>
  <table class="t">
    <thead><tr><th>STT</th><th>Họ tên</th><th>Thuộc DS</th><th>Tham dự</th><th>Đạt KT</th><th>Học phí</th><th>Kết luận</th></tr></thead>
    <tbody>
    {% for r in doc.danh_sach %}
      <tr>
        <td style="text-align:center">{{ loop.index }}</td>
        <td>{{ r.ho_ten }}</td>
        <td style="text-align:center">{{ "✔" if r.dk_thuoc_ds else "" }}</td>
        <td style="text-align:center">{{ "✔" if r.dk_tham_du else "" }}</td>
        <td style="text-align:center">{{ "✔" if r.dk_dat_kiem_tra else "" }}</td>
        <td style="text-align:center">{{ "✔" if r.dk_hoan_phi else "" }}</td>
        <td>{{ r.ket_luan or "" }}</td>
      </tr>
    {% endfor %}
    </tbody>
  </table>
  <div class="sign"><div class="b">VIỆN TRƯỞNG</div><div style="height:2.2cm"></div></div>
  <div class="bmfoot">BM28 &ndash; Phiên bản 1.0 &ndash; Hiệu lực 11/6/2026</div>
</div>
"""

BM02_HTML = _HEAD + """
  <div class="title">KẾ HOẠCH ĐÀO TẠO NĂM {{ doc.nam }}</div>
  <div style="margin:0.2cm 0"><b>Mục tiêu:</b> {{ doc.muc_tieu or "" }}</div>
  <table class="t">
    <thead><tr><th>STT</th><th>Tên khóa</th><th>Loại hình</th><th>Số khóa</th><th>Số HV</th><th>Mức thu</th><th>Quý – Địa điểm</th><th>Đơn vị</th></tr></thead>
    <tbody>
    {% for r in doc.danh_muc_khoa %}
      <tr>
        <td style="text-align:center">{{ loop.index }}</td>
        <td>{{ r.ten_khoa }}</td>
        <td>{{ r.loai_hinh or "" }}</td>
        <td style="text-align:center">{{ r.so_khoa or "" }}</td>
        <td style="text-align:center">{{ r.so_hv or "" }}</td>
        <td style="text-align:right">{{ "{:,.0f}".format(r.muc_thu_du_kien) if r.muc_thu_du_kien else "" }}</td>
        <td>{{ r.quy_dia_diem or "" }}</td>
        <td>{{ r.don_vi_phu_trach or "" }}</td>
      </tr>
    {% endfor %}
    </tbody>
  </table>
  <div class="sign"><div class="b">VIỆN TRƯỞNG</div><div style="height:2.2cm"></div></div>
  <div class="bmfoot">BM02 &ndash; Phiên bản 1.0 &ndash; Hiệu lực 11/6/2026</div>
</div>
"""


def run():
	print("PF:", _make_pf("BM28 Danh Sach Du Dieu Kien", "VTTB Xet Hoan Thanh", BM28_HTML))
	print("PF:", _make_pf("BM02 Ke Hoach Nam", "VTTB Ke Hoach Dao Tao Nam", BM02_HTML))
	frappe.db.commit()
