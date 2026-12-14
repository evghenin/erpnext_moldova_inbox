# Copyright (c) 2026, Evgheni Nemerenco and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document

from erpnext_moldova_inbox.moldova_supplier_inbox.dispatch import queue_handlers


class SupplierInboxEmail(Document):
	def after_insert(self):
		queue_handlers(self.name)

	@frappe.whitelist()
	def retry_handlers(self):
		"""Run Failed and Skipped handlers again. A processed row keeps its document."""
		changed = False
		for row in self.handlers:
			if row.status != "Skipped":
				continue
			row.status = "Queued"
			row.error = None
			changed = True
		if changed:
			self.save(ignore_permissions=True)
		queue_handlers(self.name)
		return _("Skipped handlers, failed handlers, and handlers with no row were queued again.")
