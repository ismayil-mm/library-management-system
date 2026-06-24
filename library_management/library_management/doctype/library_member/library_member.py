# Copyright (c) 2026, ismayil and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class LibraryMember(Document):
    def before_save(self):
        # This combines First and Last Name into Full Name automatically
        self.full_name = f"{self.first_name} {self.last_name or ''}".strip()