from odoo import models, api

class PosSession(models.Model):
    _inherit = "pos.session"

    def _loader_params_product_product(self):
        """Override to include packaging_ids in POS data"""
        result = super()._loader_params_product_product()
        if 'packaging_ids' not in result['search_params']['fields']:
            result['search_params']['fields'].append('packaging_ids')
        return result
    
    @api.model
    def _load_pos_data_models(self, config_id):
        data = super()._load_pos_data_models(config_id)
        data += ['product.packaging']
        return data

    def _loader_params_product_packaging(self):
        """Define loader parameters for product packaging"""
        return {
            'search_params': {
                'fields': ['name', 'barcode', 'qty', 'product_id'],
                'domain': [('barcode', '!=', False)],
            },
        }