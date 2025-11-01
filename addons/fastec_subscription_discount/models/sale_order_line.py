from odoo import api, models


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    @api.depends('order_id.plan_id')
    def _compute_discount(self):
        super()._compute_discount()
        for line in self:
            if line.recurring_invoice:
                pricing = self.env['sale.subscription.pricing']._get_first_suitable_recurring_pricing(line.product_id, line.order_id.plan_id, line.order_id.pricelist_id)
                if pricing:
                    line.discount = pricing.discount
