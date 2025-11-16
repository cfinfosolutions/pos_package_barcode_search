from odoo import fields, models, api, _
from odoo.exceptions import ValidationError

class ProductProduct(models.Model):
	_inherit = 'product.product'
	
	@api.model
	def _load_pos_data_fields(self, config_id):
		result = super()._load_pos_data_fields(config_id)
		result.append('product_uom_ids')
		return result