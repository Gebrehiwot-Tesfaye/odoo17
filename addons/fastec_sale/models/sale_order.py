from odoo import api, fields, models
from dateutil.relativedelta import relativedelta
from odoo.tools.translate import _


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    title = fields.Char()

    analytic_account_id = fields.Many2one(
        tracking=True
    )

    cost_unit_id = fields.Many2one(
        comodel_name='account.analytic.account',
        string="Cost Unit",
        tracking=True,
        copy=False, check_company=True,  # Unrequired company
        domain="['|', ('company_id', '=', False), ('company_id', '=', company_id)]"
    )

    completed = fields.Selection(
        selection=[
            ('Offen', _('Open')),
            ('Erledigt', _('Completed')),
        ],
        string='Completed',
    )

    date = fields.Date(string='Report Date')
    is_sale = fields.Boolean(compute='_compute_is_sale')

    @api.depends('state')
    def _compute_is_sale(self):
        for order in self:
            order.is_sale = order.state == 'sale'

    def _confirm_subscription(self):
        """
        Move first start date so that the project team can start the
        """
        date = fields.Date.today() + relativedelta(weeks=4)
        for sub in self:
            if not sub.start_date:
                sub.start_date = date
                sub.next_invoice_date = date
        return super(SaleOrder, self)._confirm_subscription()
