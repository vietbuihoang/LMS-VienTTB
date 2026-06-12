app_name = "lms_vienttb"
app_title = "LMS VienTTB"
app_publisher = "NIMEC"
app_description = "He thong quan ly hoat dong dao tao Vien Trang thiet bi va Cong trinh y te (NIMEC)"
app_email = "info@miyano.com.vn"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "lms_vienttb",
# 		"logo": "/assets/lms_vienttb/logo.png",
# 		"title": "LMS VienTTB",
# 		"route": "/lms_vienttb",
# 		"has_permission": "lms_vienttb.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/lms_vienttb/css/lms_vienttb.css"
# app_include_js = "/assets/lms_vienttb/js/lms_vienttb.js"

# include js, css files in header of web template
# web_include_css = "/assets/lms_vienttb/css/lms_vienttb.css"
# web_include_js = "/assets/lms_vienttb/js/lms_vienttb.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "lms_vienttb/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "lms_vienttb/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "lms_vienttb.utils.jinja_methods",
# 	"filters": "lms_vienttb.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "lms_vienttb.install.before_install"
# after_install = "lms_vienttb.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "lms_vienttb.uninstall.before_uninstall"
# after_uninstall = "lms_vienttb.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "lms_vienttb.utils.before_app_install"
# after_app_install = "lms_vienttb.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "lms_vienttb.utils.before_app_uninstall"
# after_app_uninstall = "lms_vienttb.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "lms_vienttb.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"lms_vienttb.tasks.all"
# 	],
# 	"daily": [
# 		"lms_vienttb.tasks.daily"
# 	],
# 	"hourly": [
# 		"lms_vienttb.tasks.hourly"
# 	],
# 	"weekly": [
# 		"lms_vienttb.tasks.weekly"
# 	],
# 	"monthly": [
# 		"lms_vienttb.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "lms_vienttb.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "lms_vienttb.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "lms_vienttb.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["lms_vienttb.utils.before_request"]
# after_request = ["lms_vienttb.utils.after_request"]

# Job Events
# ----------
# before_job = ["lms_vienttb.utils.before_job"]
# after_job = ["lms_vienttb.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"lms_vienttb.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []



# Fixtures (LMS-VienTTB)
# ---------------------
# Đóng gói cấu hình để di chuyển DEV -> TEST -> PROD và giữ khả năng nâng cấp.
_WF_STATES = [
	"Dự thảo", "QLKH thẩm định", "TCKT thẩm định giá", "Trình VT", "Đã phê duyệt", "Từ chối",
	"Chờ thẩm định", "Đạt có chỉnh sửa", "Trình ban hành", "Đã ban hành", "Hết hiệu lực",
	"Lấy ý kiến", "Thẩm định Hội đồng",
	"QLKH soát", "TCKT soát mức thu", "Đã đăng",
	"Mới", "Hợp lệ", "Đủ điều kiện", "Không đủ điều kiện",
	"QLKH thẩm tra", "Trả hồ sơ",
	"Chờ phát", "In - soát kép", "Đã ký đóng dấu", "Đã phát",
	"Tiếp nhận", "TTĐT xác nhận tiến độ", "TCKT lập phương án", "KTT kiểm soát", "VT duyệt", "Đã chi hoàn",
	"Xác minh danh tính", "Đang xử lý", "Hoàn tất",
	"Đàm phán", "Rà soát pháp lý", "Trình ký", "Đã ký",
]
_WF_ACTIONS = [
	"Trình thẩm định", "Đạt điều kiện", "Đạt giá", "Phê duyệt", "Từ chối", "Sửa lại",
	"Gửi thẩm định", "Đạt có chỉnh sửa", "Đạt", "Hoàn thiện", "Ban hành", "Hết hiệu lực",
	"Lấy ý kiến", "Họp Hội đồng", "Trình VT",
	"Trình soát", "Đạt pháp lý", "Ký phát hành", "Xác nhận hồ sơ", "Không đạt",
	"Trình thẩm tra", "Trả hồ sơ", "Chuyển in", "Ký đóng dấu", "Phát",
	"Xác nhận tiến độ", "Lập phương án", "Trình KTT", "Duyệt chi hoàn",
	"Xác minh", "Xử lý", "Hoàn tất",
	"Rà soát pháp lý", "Trình ký", "Ký hợp đồng",
]
_WF_DOCTYPES = [
	"VTTB De Xuat Mo Khoa", "VTTB Chuong Trinh", "VTTB Ke Hoach Dao Tao Nam",
	"VTTB Thong Bao Tuyen Sinh", "VTTB Dang Ky Hoc Vien",
	"VTTB Xet Hoan Thanh", "VTTB So Cap", "VTTB De Nghi Hoan Phi",
	"VTTB Yeu Cau Chu The", "VTTB Hop Dong Dao Tao",
]

fixtures = [
	{"dt": "Role", "filters": [["name", "like", "VTTB %"]]},
	{"dt": "Workflow", "filters": [["name", "like", "WF-%"]]},
	{"dt": "Workflow State", "filters": [["name", "in", _WF_STATES]]},
	{"dt": "Workflow Action Master", "filters": [["name", "in", _WF_ACTIONS]]},
	{"dt": "Custom Field", "filters": [["dt", "in", _WF_DOCTYPES], ["fieldname", "=", "workflow_state"]]},
	{"dt": "Custom Field", "filters": [["fieldname", "like", "vttb_%"]]},
]


# Phân quyền mức bản ghi (LMS-VienTTB)
# -----------------------------------
permission_query_conditions = {
	"VTTB Khoa Dao Tao": "lms_vienttb.permissions.khoa_dao_tao_query",
}

has_permission = {
	"VTTB Khoa Dao Tao": "lms_vienttb.permissions.khoa_dao_tao_has_permission",
}


# Scheduler "đồng hồ" thời hạn (LMS-VienTTB, Bảng 8.2)
# --------------------------------------------------
scheduler_events = {
	"daily": [
		"lms_vienttb.utils.dong_ho_cap_chung_chi",
	],
}


# Cầu nối e-learning LMS (FR-20/QT37)
# ----------------------------------
doc_events = {
	"LMS Quiz Submission": {
		"on_update": "lms_vienttb.lms_bridge.dong_bo_quiz",
	},
}
