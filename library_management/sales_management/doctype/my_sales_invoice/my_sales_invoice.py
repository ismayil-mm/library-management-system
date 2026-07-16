import frappe
from frappe.model.document import Document
from frappe.model.mapper import get_mapped_doc

class MySalesInvoice(Document):
    pass
    



@frappe.whitelist()
def make_my_payment_entry(source_name, target_doc=None):

    doc = get_mapped_doc(
        "My Sales Invoice",
        source_name,
        {
            "My Sales Invoice": {
                "doctype": "My Payment Entry",
                "field_map": {
                    "invoice_date": "posting_date",
                    "name": "reference_invoice",
                    "grand_total": "paid_amount"
                    
                }
            }
        },
        target_doc
    )

    return doc