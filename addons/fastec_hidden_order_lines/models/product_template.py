from odoo import models, fields, api

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    hide_in_orders = fields.Boolean(default=False)
