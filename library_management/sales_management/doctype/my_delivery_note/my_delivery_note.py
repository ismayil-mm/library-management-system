import frappe
from frappe.model.document import Document
from frappe.model.mapper import get_mapped_doc




class MyDeliveryNote(Document):
	pass



@frappe.whitelist()
def make_my_sales_invoice(source_name, target_doc=None):

	doc= get_mapped_doc(
		"My Delivery Note",
		source_name,
		{
			"My Delivery Note":{
				"doctype": "My Sales Invoice",
				"field_map":{
					"delivery_date": "invoice_date"
				}

			},

			"My Delivery Note Item":{
				"doctype": "My Sales Invoice Item"
			}
		}, 
		target_doc
	)
	return doc


