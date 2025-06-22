/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { ProductProduct } from "@point_of_sale/app/models/product_product";

patch(ProductProduct.prototype, {
    get searchString() {
        const fields = ["display_name", "barcode", "default_code"]
        const baseFields = fields.map((field) => this[field] || "").filter(Boolean)

        const packagingBarcodes = []
        if (this.packaging_ids) {
            this.packaging_ids.forEach((pkg) => {
                if (pkg && pkg.barcode) {
                packagingBarcodes.push(pkg.barcode)
                }
            });
        }
        
        return [...baseFields, ...packagingBarcodes].filter(Boolean).join(" ")
    },
});
