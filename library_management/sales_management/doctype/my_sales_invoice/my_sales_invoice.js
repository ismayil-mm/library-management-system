

frappe.ui.form.on("My Sales Invoice",{
    refresh(frm) {
        if(!frm.is_new() && frm.doc.docstatus===1) {


            frm.add_custom_button(

                __("My Payment Entry"),
                ()=>
                    frm.events.make_my_payment_entry(frm),
                    __("Create")
                

            )

        }
        },

        make_my_payment_entry(frm){

            frappe.model.open_mapped_doc({

                method: "library_management.sales_management.doctype.my_sales_invoice.my_sales_invoice.make_my_payment_entry",
                frm:frm
            })

}

})

