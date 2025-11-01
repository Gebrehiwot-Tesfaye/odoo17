from odoo import api, fields, models


class SaleSubscriptionPricing(models.Model):
    _inherit = 'sale.subscription.pricing'

    discount = fields.Float(digits='Discount', default=0.0)
    discounted_price = fields.Float(readonly=True, compute='_compute_discounted_price', digits='Product Price')

    @api.depends('discount', 'price')
    def _compute_discounted_price(self):
        for record in self:
            record.discounted_price = record.price - record.discount * record.price / 100

