frappe.ui.form.on("Sales Quotation", {
    refresh(frm) {

        if (frm.doc.docstatus === 1) {

            frm.add_custom_button(
                __("My Sales Order"),
                function () {
                    frm.events.make_my_sales_order(frm);
                },
                __("Create")
            );

        }

    },

    make_my_sales_order(frm) {

        frappe.model.open_mapped_doc({
            method: "library_management.sales_management.doctype.sales_quotation.sales_quotation.make_my_sales_order",
            frm: frm
        });

    }

});


frappe.ui.form.on("Sales Quotation Item", {

    qty(frm, cdt, cdn) {

        let row = locals[cdt][cdn];

        let amount = (row.qty || 0) * (row.rate || 0);

        frappe.model.set_value(cdt, cdn, "amount", amount);

        calculate_grand_total(frm);
    },

    rate(frm, cdt, cdn) {

        let row = locals[cdt][cdn];

        let amount = (row.qty || 0) * (row.rate || 0);

        frappe.model.set_value(cdt, cdn, "amount", amount);

        calculate_grand_total(frm);
    }

});


function calculate_grand_total(frm) {

    let total = 0;

    frm.doc.items.forEach(function(row) {
        total += row.amount || 0;
    });

    frm.set_value("grand_total", total);

}