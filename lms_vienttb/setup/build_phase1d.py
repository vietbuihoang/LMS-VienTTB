# Copyright (c) 2026, NIMEC and contributors
# Phase 1d: Workflow WF-02 (De Xuat Mo Khoa), WF-03 (Chuong Trinh) + Workspace "Quản lý Đào tạo".
# Chạy: bench --site <site> execute lms_vienttb.setup.build_phase1d.run

import json
import frappe


def _ensure_state(name, style=""):
	if not frappe.db.exists("Workflow State", name):
		frappe.get_doc({"doctype": "Workflow State", "workflow_state_name": name,
		                "style": style}).insert(ignore_permissions=True)


def _ensure_action(name):
	if not frappe.db.exists("Workflow Action Master", name):
		frappe.get_doc({"doctype": "Workflow Action Master",
		                "workflow_action_name": name}).insert(ignore_permissions=True)


def _make_workflow(wf_name, doctype, states, transitions):
	for s in states:
		_ensure_state(s["state"], s.get("style", ""))
	for t in transitions:
		_ensure_action(t["action"])
	if frappe.db.exists("Workflow", wf_name):
		frappe.delete_doc("Workflow", wf_name, force=1)
	doc = frappe.get_doc({
		"doctype": "Workflow",
		"workflow_name": wf_name,
		"document_type": doctype,
		"is_active": 1,
		"override_status": 1,
		"workflow_state_field": "workflow_state",
		"send_email_alert": 0,
		"states": [{"state": s["state"], "doc_status": s["doc_status"],
		            "allow_edit": s["allow_edit"], "style": s.get("style", "")} for s in states],
		"transitions": [{"state": t["state"], "action": t["action"],
		                 "next_state": t["next_state"], "allowed": t["allowed"]} for t in transitions],
	})
	doc.insert(ignore_permissions=True)
	return doc.name


def _wf02():
	# WF-02 — Đề xuất mở khóa
	states = [
		{"state": "Dự thảo", "doc_status": "0", "allow_edit": "VTTB TTDT Manager", "style": "Warning"},
		{"state": "QLKH thẩm định", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "TCKT thẩm định giá", "doc_status": "0", "allow_edit": "VTTB TCKT Ke Toan"},
		{"state": "Trình VT", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Info"},
		{"state": "Đã phê duyệt", "doc_status": "1", "allow_edit": "VTTB Vien Truong", "style": "Success"},
		{"state": "Từ chối", "doc_status": "0", "allow_edit": "VTTB TTDT Manager", "style": "Danger"},
	]
	transitions = [
		{"state": "Dự thảo", "action": "Trình thẩm định", "next_state": "QLKH thẩm định", "allowed": "VTTB TTDT Manager"},
		{"state": "QLKH thẩm định", "action": "Đạt điều kiện", "next_state": "TCKT thẩm định giá", "allowed": "VTTB QLKH Manager"},
		{"state": "TCKT thẩm định giá", "action": "Đạt giá", "next_state": "Trình VT", "allowed": "VTTB TCKT Ke Toan"},
		{"state": "Trình VT", "action": "Phê duyệt", "next_state": "Đã phê duyệt", "allowed": "VTTB Vien Truong"},
		{"state": "Trình VT", "action": "Từ chối", "next_state": "Từ chối", "allowed": "VTTB Vien Truong"},
		{"state": "Từ chối", "action": "Sửa lại", "next_state": "Dự thảo", "allowed": "VTTB TTDT Manager"},
	]
	return _make_workflow("WF-02 De Xuat Mo Khoa", "VTTB De Xuat Mo Khoa", states, transitions)


def _wf03():
	# WF-03 — Chương trình (Đã ban hành = submit)
	states = [
		{"state": "Dự thảo", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Warning"},
		{"state": "Chờ thẩm định", "doc_status": "0", "allow_edit": "VTTB CM Expert"},
		{"state": "Đạt có chỉnh sửa", "doc_status": "0", "allow_edit": "VTTB QLKH Manager"},
		{"state": "Trình ban hành", "doc_status": "0", "allow_edit": "VTTB QLKH Manager", "style": "Info"},
		{"state": "Đã ban hành", "doc_status": "1", "allow_edit": "VTTB Vien Truong", "style": "Success"},
		{"state": "Hết hiệu lực", "doc_status": "2", "allow_edit": "VTTB QLKH Manager", "style": "Danger"},
	]
	transitions = [
		{"state": "Dự thảo", "action": "Gửi thẩm định", "next_state": "Chờ thẩm định", "allowed": "VTTB QLKH Manager"},
		{"state": "Chờ thẩm định", "action": "Đạt có chỉnh sửa", "next_state": "Đạt có chỉnh sửa", "allowed": "VTTB CM Expert"},
		{"state": "Chờ thẩm định", "action": "Đạt", "next_state": "Trình ban hành", "allowed": "VTTB QLKH Manager"},
		{"state": "Đạt có chỉnh sửa", "action": "Hoàn thiện", "next_state": "Trình ban hành", "allowed": "VTTB QLKH Manager"},
		{"state": "Trình ban hành", "action": "Ban hành", "next_state": "Đã ban hành", "allowed": "VTTB Vien Truong"},
		{"state": "Đã ban hành", "action": "Hết hiệu lực", "next_state": "Hết hiệu lực", "allowed": "VTTB QLKH Manager"},
	]
	return _make_workflow("WF-03 Chuong Trinh", "VTTB Chuong Trinh", states, transitions)


def _workspace():
	name = "Quản lý Đào tạo"
	cards = [
		("Kế hoạch & Khóa học", [("VTTB Khoa Dao Tao", "Khóa đào tạo"), ("VTTB De Xuat Mo Khoa", "Đề xuất mở khóa")]),
		("Chương trình & Tài liệu", [("VTTB Chuong Trinh", "Chương trình"), ("VTTB Tai Lieu", "Tài liệu"),
		                              ("VTTB Phieu Tham Dinh", "Phiếu thẩm định"), ("VTTB Quyet Dinh", "Quyết định")]),
		("Giảng viên", [("VTTB Giang Vien", "Danh bạ giảng viên")]),
	]
	links = []
	content = []
	for card_label, items in cards:
		links.append({"type": "Card Break", "label": card_label})
		for dt, lbl in items:
			links.append({"type": "Link", "link_type": "DocType", "link_to": dt,
			              "label": lbl, "onboard": 0})
		content.append({"id": frappe.generate_hash(length=10), "type": "card",
		                "data": {"card_name": card_label, "col": 4}})
	if frappe.db.exists("Workspace", name):
		frappe.delete_doc("Workspace", name, force=1)
	frappe.get_doc({
		"doctype": "Workspace", "title": name, "label": name,
		"public": 1, "module": "LMS VienTTB", "icon": "education",
		"content": json.dumps([{"id": "hdr", "type": "header",
		                        "data": {"text": "<b>Quản lý Đào tạo — LMS-VienTTB</b>", "col": 12}}] + content),
		"links": links,
	}).insert(ignore_permissions=True)
	return name


def run():
	print("WF-02:", _wf02())
	print("WF-03:", _wf03())
	print("Workspace:", _workspace())
	frappe.db.commit()
