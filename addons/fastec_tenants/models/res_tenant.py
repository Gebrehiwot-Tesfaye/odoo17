from odoo import fields, models, api, _


class Tenant(models.Model):
    _name = 'res.tenant'
    _description = "Tenant"

    guid = fields.Char()

    display_name = fields.Char()

    name = fields.Char(string='Name')

    code = fields.Char(string='Code')

    active = fields.Boolean(default=True)

    partner_id = fields.Many2one(
        comodel_name='res.partner',
        string='Partner',
        ondelete='set null',
        domain="[('is_company', '=', True)]",
    )

    @api.model
    def create(self, vals):
        tenant = super().create(vals)
        if tenant.partner_id:
            tenant.partner_id.tenant_ids = [(4, tenant.id)]
        return tenant

    def write(self, vals):
        for tenant in self:
            old_partner = tenant.partner_id
            res = super(Tenant, tenant).write(vals)
            new_partner = tenant.partner_id
            if 'partner_id' in vals:
                if old_partner and old_partner != new_partner:
                    old_partner.tenant_ids = [(3, tenant.id)]
                if new_partner and new_partner != old_partner:
                    new_partner.tenant_ids = [(4, tenant.id)]
            return res

    def unlink(self):
        for tenant in self:
            if tenant.partner_id:
                tenant.partner_id.tenant_ids = [(3, tenant.id)]
        return super().unlink()

    # orders
    sale_order_count = fields.Integer(
        string='Sale Order Count',
        compute='_compute_sale_order_count',
    )

    def _compute_sale_order_count(self):
        for record in self:
            record.sale_order_count = self.env['sale.order'].search_count([('tenant_id', '=', record.id)])

    def action_view_sale_order(self):
        action = self.env['ir.actions.act_window']._for_xml_id('sale.act_res_partner_2_sale_order')
        action['domain'] = [('tenant_id', '=', self.id)]
        return action

    # subscriptions
    subscription_count = fields.Integer(string='Subscriptions', compute='_compute_subscription_count')

    def _compute_subscription_count(self):
        for record in self:
            record.subscription_count = self.env['sale.order'].search_count([('tenant_id', '=', record.id), ('is_subscription', '=', 'True'), ('subscription_state', 'in', ['3_progress', '6_churn', '4_paused'])])

    def open_related_subscription(self):
        self.ensure_one()
        action = {
            "type": "ir.actions.act_window",
            "res_model": "sale.order",
            "name": _("Tenant Subscription"),
            "domain": [('is_subscription', '=', True), ('subscription_state', 'in', ['3_progress', '6_churn', '4_paused'])],
            "context": {
                'search_default_tenant_id': [self.id],
                'default_tenant_id': self.id,
            }
        }

        subscription_ids = self.env['sale.order'].search_read(
            domain=[('tenant_id', '=', self.id), ('is_subscription', '=', 'True'), ('subscription_state', 'in', ['3_progress', '6_churn', '4_paused'])],
            fields=['id']
        )
        if len(subscription_ids) == 1:
            action['res_id'] = subscription_ids[0]['id']
            action['views'] = [(self.env.ref('sale_subscription.sale_subscription_primary_form_view').id, 'form')]
        else:
            action['views'] = [(self.env.ref('sale_subscription.sale_subscription_view_tree').id, 'list'), (self.env.ref('sale_subscription.sale_subscription_primary_form_view').id, 'form')]
            action['search_view_id'] = [self.env.ref('sale_subscription.sale_subscription_view_search').id]
        return action

    # order lines
    sale_order_line_count = fields.Integer(
        string='Sale Order Line Count',
        compute='_compute_sale_order_line_count',
    )

    def _compute_sale_order_line_count(self):
        for record in self:
            orders = self.env['sale.order'].search([('tenant_id', '=', record.id)])
            record.sale_order_line_count = self.env['sale.order.line'].search_count([('order_id', 'in', orders.ids)])
