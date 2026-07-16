


frappe.ui.form.on("My Delivery Note",{
    refresh(frm){
        if(!frm.is_new()  && frm.doc.docstatus===1) {

            frm.add_custom_button(
                __("My Sales Invoice"),
                ()=>
                    frm.events.make_my_sales_invoice(frm),
                    __("create")
                
            )
        }

        },


        make_my_sales_invoice(frm){
            frappe.model.open_mapped_doc({
                method: "library_management.sales_management.doctype.my_delivery_note.my_delivery_note.make_my_sales_invoice",
                frm: frm

            })
        
    }
})