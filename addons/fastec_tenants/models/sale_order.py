from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    tenant_id = fields.Many2one(
        comodel_name='res.tenant',
        string='Tenant',
        tracking=True
    )

    def action_confirm(self):
        res = super(SaleOrder, self).action_confirm()
        for order in self:
            if order.tenant_id and order.partner_id:
                if order.tenant_id.id not in order.partner_id.commercial_partner_id.tenant_ids.ids:
                    order.partner_id.commercial_partner_id.write({
                        'tenant_ids': [(4, order.tenant_id.id)]
                    })
        return res
