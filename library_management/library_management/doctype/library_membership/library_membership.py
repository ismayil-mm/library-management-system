# Copyright (c) 2026, ismayil and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus
from frappe.utils import add_days, getdate

class LibraryMembership(Document):
    def validate(self):
        # 1. Ensure From Date exists
        if not self.from_date:
            frappe.throw("From Date is mandatory.")
        
        # 2. Logical Validation: To Date cannot be before From Date
        if self.to_date and getdate(self.to_date) < getdate(self.from_date):
            frappe.throw("To Date cannot be earlier than From Date.")

    def before_submit(self):
        # 3. Prevent overlapping active memberships
        exists = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "to_date": (">", self.from_date),
                "name": ("!=", self.name)
            },
        )
        if exists:
            frappe.throw("There is already an active membership for this member")

        # 4. Auto-calculate to_date if it is empty
        if not self.to_date:
            loan_period = frappe.db.get_single_value("Library Settings", "loan_period")
            self.to_date = add_days(self.from_date, loan_period or 30)