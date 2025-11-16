import { patch } from "@web/core/utils/patch";
import { ProductProduct } from "@point_of_sale/app/models/product_product";

patch(ProductProduct.prototype, {
    get searchString() {
        const base = super.searchString || "";
        const packagingBarcodes = [];
        
        if (this.product_uom_ids?.length) {
            for (const pkg of this.product_uom_ids) {
                if (pkg?.barcode) {
                    packagingBarcodes.push(pkg?.barcode);
                }
            }
        }
        const extra = packagingBarcodes.join(" ");
        return [base, extra].filter(Boolean).join(" ");
    }
});