

frappe.ui.form.on("My Sales Order", {
    refresh(frm) {

        if (!frm.is_new() && frm.doc.docstatus === 1) {

            frm.add_custom_button(
                __("My Delivery Note"),
                function () {
                    frm.events.make_my_delivery_note(frm);
                },
                __("Create")
            );

        }

    },

   make_my_delivery_note(frm) {

    frappe.model.open_mapped_doc({
        method: "library_management.sales_management.doctype.my_sales_order.my_sales_order.make_my_delivery_note",
        frm: frm
    });

}

});