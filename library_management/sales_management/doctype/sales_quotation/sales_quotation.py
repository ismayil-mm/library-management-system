import frappe
from frappe.model.document import Document
from frappe.model.mapper import get_mapped_doc
from frappe.utils import flt


class SalesQuotation(Document):

    def validate(self):
        self.calculate_amounts()
        self.validate_items()
        self.validate_duplicate_items()


    def calculate_amounts(self):
        total = 0

        for item in self.items:
            item.amount = flt(item.qty) * flt(item.rate)
            total += flt(item.amount)

        self.grand_total = total


    def validate_items(self):

        for item in self.items:

          if item.qty <= 0:
            frappe.throw("Quantity must be greater than zero")

          if item.rate <= 0:
            frappe.throw("Rate must be greater than zero")

        if self.grand_total <= 0:
           frappe.throw("Grand Total must be greater than zero")  

        if not self.items:
          frappe.throw("Please add at least one item.")

        if not self.customer:
           frappe.throw("Customer is required")  

    def validate_duplicate_items(self):

      item_list = []

      for item in self.items:

        if item.item in item_list:
            frappe.throw(f"Duplicate Item: {item.item}")

        item_list.append(item.item)


@frappe.whitelist()
def make_my_sales_order(source_name, target_doc=None):

    doc = get_mapped_doc(
        "Sales Quotation",
        source_name,
        {
            "Sales Quotation": {
                "doctype": "My Sales Order",
                "field_map": {
                    "transaction_date": "order_date",
					"grand_total": "grand_total",
					"status": "status",
                    "name": "sales_quotation"
                }
            },

            "Sales Quotation Item": {
                "doctype": "My Sales Order Item"
            }
        },
        target_doc
    )

    return doc




