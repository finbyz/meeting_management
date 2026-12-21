from frappe import _

MEETING_DOCTYPES = ["Meeting Schedule", "Meeting"]


def _add_meetings(data):
	"""Add Meeting Schedule and Meeting to a standard ERPNext dashboard without replacing it."""
	data.setdefault("non_standard_fieldnames", {})
	for doctype in MEETING_DOCTYPES:
		data["non_standard_fieldnames"][doctype] = "party"
	data.setdefault("transactions", [])
	data["transactions"].append({"label": _("Meeting"), "items": MEETING_DOCTYPES})
	return data


# Lead dashboard (override_doctype_dashboards in hooks.py)
def lead_get_data(data):
	return _add_meetings(data)


# Customer dashboard (override_doctype_dashboards in hooks.py)
def customer_get_data(data):
	return _add_meetings(data)
