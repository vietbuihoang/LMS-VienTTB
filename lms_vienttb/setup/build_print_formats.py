# Copyright (c) 2026, NIMEC and contributors
# Print Format (bản in pháp lý) — BM29 Chứng chỉ/GCN, BM09 Quyết định.
# Thể thức NĐ 30/2020/NĐ-CP; chân trang mã BM – phiên bản – ngày hiệu lực.
# Chạy: bench --site <site> execute lms_vienttb.setup.build_print_formats.run

import frappe

# ---- BM29: Chứng chỉ / Giấy chứng nhận (khổ ngang 19x27cm) ----
BM29_HTML = """
<style>
  .vttb-cert { width: 26cm; min-height: 18.5cm; margin: 0 auto; padding: 1.2cm 1.6cm;
    border: 3px double #1a3a6b; font-family: "Times New Roman", serif; color: #14213d;
    box-sizing: border-box; position: relative; }
  .vttb-cert .head { display: flex; justify-content: space-between; text-align: center; }
  .vttb-cert .head .col { width: 48%; }
  .vttb-cert .org { font-size: 13pt; }
  .vttb-cert .org b { font-size: 13pt; }
  .vttb-cert .nation { font-size: 13pt; font-weight: bold; }
  .vttb-cert .motto { font-size: 13pt; font-weight: bold; }
  .vttb-cert .uline { border-bottom: 1px solid #14213d; width: 55%; margin: 2px auto 0; }
  .vttb-cert .title { text-align: center; font-size: 30pt; font-weight: bold; letter-spacing: 3px;
    color: #1a3a6b; margin: 0.7cm 0 0.1cm; }
  .vttb-cert .subtitle { text-align: center; font-size: 15pt; font-weight: bold; margin-bottom: 0.6cm; }
  .vttb-cert .body { font-size: 14pt; line-height: 1.9; padding: 0 1cm; }
  .vttb-cert .body .name { font-size: 17pt; text-align: center; margin: 0.2cm 0; }
  .vttb-cert .foot { display: flex; justify-content: space-between; align-items: flex-end;
    margin-top: 0.8cm; padding: 0 1cm; }
  .vttb-cert .reg { font-size: 12pt; }
  .vttb-cert .sign { text-align: center; font-size: 13pt; width: 8cm; }
  .vttb-cert .sign .signer { font-weight: bold; margin-top: 2px; }
  .vttb-cert .sign .space { height: 2.4cm; }
  .vttb-cert .bmfoot { position: absolute; bottom: 0.4cm; left: 1.6cm; font-size: 8pt; color: #777;
    font-style: italic; }
</style>
<div class="vttb-cert">
  <div class="head">
    <div class="col">
      <div class="org">BỘ Y TẾ</div>
      <div class="org"><b>VIỆN TRANG THIẾT BỊ VÀ<br>CÔNG TRÌNH Y TẾ</b></div>
      <div class="uline"></div>
    </div>
    <div class="col">
      <div class="nation">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div>
      <div class="motto">Độc lập - Tự do - Hạnh phúc</div>
      <div class="uline"></div>
    </div>
  </div>
  <div class="title">{{ "CHỨNG CHỈ" if doc.loai in ("C1", "C5") else "GIẤY CHỨNG NHẬN" }}</div>
  <div class="subtitle">{{ "ĐÀO TẠO LIÊN TỤC" if doc.loai != "C3" else "CẬP NHẬT KIẾN THỨC Y KHOA LIÊN TỤC" }}</div>
  <div class="body">
    <p>Viện trưởng Viện Trang thiết bị và Công trình y tế chứng nhận:</p>
    <p class="name">Ông/Bà: <b>{{ doc.ho_ten }}</b></p>
    <p style="text-align:center">
      Ngày sinh: {{ frappe.utils.formatdate(doc.ngay_sinh) if doc.ngay_sinh else "............" }}
      &nbsp;&nbsp;&middot;&nbsp;&nbsp; Đơn vị: {{ doc.don_vi or "............" }}
    </p>
    <p style="text-align:center">Đã hoàn thành khóa đào tạo:</p>
    <p style="text-align:center; font-size:15pt"><b>{{ doc.ten_khoa or "" }}</b></p>
    <p style="text-align:center">
      Thời lượng: {{ doc.so_tiet or 0 }} tiết{% if doc.gio_tin_chi %}
      &nbsp;&middot;&nbsp; {{ doc.gio_tin_chi }} giờ tín chỉ{% endif %}
    </p>
  </div>
  <div class="foot">
    <div class="reg">
      Số hiệu: <b>{{ doc.so_hieu }}</b><br>
      Số vào sổ cấp: {{ doc.so_vao_so or "" }}
    </div>
    <div class="sign">
      <div>Hà Nội, ngày ...... tháng ...... năm {{ doc.nam or "......" }}</div>
      <div class="signer">VIỆN TRƯỞNG</div>
      <div class="space"></div>
    </div>
  </div>
  <div class="bmfoot">BM29 &ndash; Phiên bản 1.0 &ndash; Hiệu lực 11/6/2026</div>
</div>
"""

# ---- BM09: Quyết định (thể thức NĐ 30/2020) ----
BM09_HTML = """
<style>
  .vttb-qd { font-family: "Times New Roman", serif; font-size: 13pt; color: #000; line-height: 1.5; }
  .vttb-qd .head { display: flex; justify-content: space-between; text-align: center; }
  .vttb-qd .head .col { width: 48%; }
  .vttb-qd .b { font-weight: bold; }
  .vttb-qd .uline { border-bottom: 1px solid #000; width: 60%; margin: 2px auto; }
  .vttb-qd .title { text-align: center; font-weight: bold; margin: 0.6cm 0 0.1cm; }
  .vttb-qd .trichyeu { text-align: center; font-style: italic; margin-bottom: 0.5cm; }
  .vttb-qd .sign { float: right; text-align: center; width: 7cm; margin-top: 0.4cm; }
  .vttb-qd .bmfoot { font-size: 8pt; color: #777; font-style: italic; margin-top: 1cm; }
</style>
<div class="vttb-qd">
  <div class="head">
    <div class="col">
      <div class="b">BỘ Y TẾ</div>
      <div class="b">VIỆN TTB VÀ CÔNG TRÌNH Y TẾ</div>
      <div class="uline"></div>
      <div>Số: {{ doc.so_van_ban or "....." }}/QĐ-VTTBCTYT</div>
    </div>
    <div class="col">
      <div class="b">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div>
      <div class="b">Độc lập - Tự do - Hạnh phúc</div>
      <div class="uline"></div>
      <div><i>Hà Nội, {{ frappe.utils.formatdate(doc.ngay_ky) if doc.ngay_ky else "ngày ... tháng ... năm ..." }}</i></div>
    </div>
  </div>
  <div class="title">QUYẾT ĐỊNH</div>
  <div class="trichyeu">{{ doc.trich_yeu or "" }}</div>
  <div class="b" style="text-align:center">VIỆN TRƯỞNG VIỆN TRANG THIẾT BỊ VÀ CÔNG TRÌNH Y TẾ</div>
  <div style="margin-top:0.3cm">{{ doc.can_cu or "" }}</div>
  <div class="sign">
    <div class="b">VIỆN TRƯỞNG</div>
    <div style="height:2.2cm"></div>
    <div>{{ doc.nguoi_ky or "" }}</div>
  </div>
  <div style="clear:both"></div>
  <div class="bmfoot">BM09 &ndash; Phiên bản 1.0 &ndash; Hiệu lực 11/6/2026 (thể thức NĐ 30/2020/NĐ-CP)</div>
</div>
"""


def _make_pf(name, doctype, html):
	if frappe.db.exists("Print Format", name):
		frappe.delete_doc("Print Format", name, force=1)
	frappe.get_doc({
		"doctype": "Print Format", "name": name, "doc_type": doctype,
		"module": "LMS VienTTB", "print_format_type": "Jinja", "standard": "Yes",
		"custom_format": 1, "disabled": 0, "html": html,
	}).insert(ignore_permissions=True)
	return name


def run():
	print("PF:", _make_pf("BM29 Chung Chi", "VTTB So Cap", BM29_HTML))
	print("PF:", _make_pf("BM09 Quyet Dinh", "VTTB Quyet Dinh", BM09_HTML))
	frappe.db.commit()
