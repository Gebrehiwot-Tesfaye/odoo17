from odoo import api, fields, models


class SaleSubscriptionCloseReasonWizard(models.TransientModel):
    _inherit = 'sale.subscription.close.reason.wizard'

    end_date = fields.Date(string='End Date', required=True)

    @api.model
    def default_get(self, default_fields):
        defaults = super().default_get(default_fields)
        if 'end_date' in default_fields or 'close_reason_id' in default_fields:
            so = self.env['sale.order'].browse(self.env.context.get('active_id'))
            if 'end_date' in default_fields and so:
                defaults['end_date'] = so.end_date or fields.Date.today()
            if 'close_reason_id' in default_fields and so:
                defaults['close_reason_id'] = so.close_reason_id or False
        return defaults

    def set_close(self):
        """
        Overwritten to include end date.
        """
        self.ensure_one()
        so = self.env['sale.order'].browse(self.env.context.get('active_id'))
        so.set_close(close_reason_id=self.close_reason_id.id, end_date=self.end_date)