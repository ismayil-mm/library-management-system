import frappe
from frappe.model.document import Document
from frappe.model.mapper import get_mapped_doc


class MySalesOrder(Document):
    

    def on_submit(self):

        frappe.db.set_value(
            "Sales Quotation",
            self.sales_quotation,
            "status",
            "Ordered"
        )


@frappe.whitelist()
def make_my_delivery_note(source_name, target_doc=None):

    doc = get_mapped_doc(
        "My Sales Order",
        source_name,
        {
            "My Sales Order": {
                "doctype": "My Delivery Note",
                "field_map": {
                    "order_date": "delivery_date"
                }
            },
            "My Sales Order Item": {
                "doctype": "My Delivery Note Item"
            }
        },
        target_doc
    )

    return doc