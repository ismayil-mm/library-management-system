# Copyright (c) 2026, ismayil and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryTransaction(Document):

    def before_submit(self):

        # ISSUE
        if self.type == "Issue":
            self.validate_issue()
            self.validate_maximum_limit()

            article = frappe.get_doc("Article", self.article)
            article.status = "Issued"
            article.save()

        # RETURN
        elif self.type == "Return":
            self.validate_return()
            self.validate_return_member()

            article = frappe.get_doc("Article", self.article)
            article.status = "Available"
            article.save()


    def validate_issue(self):
        self.validate_membership()

        article = frappe.get_doc("Article", self.article)

        if article.status == "Issued":
            frappe.throw("Article is already issued by another member")


    def validate_return(self):

        article = frappe.get_doc("Article", self.article)

        if article.status == "Available":
            frappe.throw("Article cannot be returned without being issued first")


    def validate_return_member(self):

        # Find the latest submitted Issue transaction
        issue = frappe.get_all(
            "Library Transaction",
            filters={
                "article": self.article,
                "type": "Issue",
                "docstatus": DocStatus.submitted(),
            },
            fields=["library_member", "creation"],
            order_by="creation desc",
            limit=1,
        )

        # Safety check
        if not issue:
            frappe.throw("No Issue transaction found for this article.")

        # Compare the member
        if issue[0].library_member != self.library_member:
            frappe.throw(
                f"This article was issued to {issue[0].library_member}. "
                "Only the same member can return it."
            )


    def validate_maximum_limit(self):

        max_articles = frappe.db.get_single_value(
            "Library Settings",
            "max_articles"
        )

        count = frappe.db.count(
            "Library Transaction",
            {
                "library_member": self.library_member,
                "type": "Issue",
                "docstatus": DocStatus.submitted(),
            },
        )

        if count >= (max_articles or 0):
            frappe.throw("Maximum limit reached for issuing articles")


    def validate_membership(self):

        valid_membership = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "from_date": ("<", self.date),
                "to_date": (">", self.date),
            },
        )

        if not valid_membership:
            frappe.throw("The member does not have a valid membership")