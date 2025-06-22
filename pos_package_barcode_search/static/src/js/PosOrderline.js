import { Orderline } from "@point_of_sale/app/generic_components/orderline/orderline";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import { patch } from "@web/core/utils/patch";

patch(PosOrderline.prototype, {

    setup() {
        super.setup(...arguments);
        this.packaging_ids = this.packaging_ids || [];
    },

    getDisplayData() {
        const packaging = this.get_product()?.packaging_ids || [];
        const safePackaging = Array.isArray(packaging) && typeof packaging[0] === 'object'
            ? packaging.map(p => ({
                id: p.id,
                name: p.name,
                barcode: p.barcode,
                qty: p.qty,
            }))
            : packaging;
        
        return {
            ...super.getDisplayData(),
            packaging_ids: safePackaging,
        };
    },
});

patch(Orderline, {
    props: {
        ...Orderline.props,
        line: {
            ...Orderline.props.line,
            shape: {
                ...Orderline.props.line.shape,
                packaging_ids: { type: Array, optional: true  },
            },
        },
    },
});
