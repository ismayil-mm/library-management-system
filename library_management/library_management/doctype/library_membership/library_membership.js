// Copyright (c) 2026, ismayil and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Library Membership", {
// 	refresh(frm) {

// 	},
// });



frappe.ui.form.on('Library Membership', {
    // 1. Trigger when a field changes
    library_member: function(frm) {
        if (frm.doc.library_member) {
            frappe.msgprint("Member selected! Fetching details...");
        }
    },

    // 2. Add a Custom Button
    refresh: function(frm) {
        if (!frm.is_new() && frm.doc.docstatus === 1) {
            frm.add_custom_button('Print Membership Card', () => {
                frappe.msgprint("Printing card for " + frm.doc.library_member);
            });
        }
    },

    // 3. Dynamic Field Logic
    membership_type: function(frm) {
        if (frm.doc.membership_type === 'Lifetime') {
            frm.set_df_property('amount', 'read_only', 1);
        } else {
            frm.set_df_property('amount', 'read_only', 0);
        }
    }
});


