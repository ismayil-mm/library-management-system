// Copyright (c) 2026, ismayil and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Article", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Article", {
    refresh(frm) {
        console.log("Article JS is running!"); // Check your F12 Console for this
        
        if (frm.is_new()) {
            console.log("Form is new, skipping buttons.");
            return;
        }

        console.log("Current status is: " + frm.doc.status);
        
        // Force a button to show regardless of status to test
        frm.add_custom_button("Test Button", () => {
            frappe.msgprint("Button works!");
        }, "Library Actions");
    }
});

frappe.ui.form.on("Article", {
    refresh(frm) {
        // Only add buttons if the document is saved and not new
        if (frm.is_new()) return;

        // Group buttons under "Library Actions"
        if (frm.doc.status === "Available") {
            frm.add_custom_button("Issue Book", () => {
                frappe.new_doc("Library Transaction", {
                    article: frm.doc.name,
                    type: "Issue"
                });
            }, "Library Actions");
        }

        if (frm.doc.status === "Issued") {
            frm.add_custom_button("Return Book", () => {
                frappe.new_doc("Library Transaction", {
                    article: frm.doc.name,
                    type: "Return"
                });
            }, "Library Actions");
        }
    }
});