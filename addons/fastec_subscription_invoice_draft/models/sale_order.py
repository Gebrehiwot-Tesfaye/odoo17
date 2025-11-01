from odoo import api, models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    @api.model
    def _process_auto_invoice(self, invoice):
        """
        Overwritten to leave invoice in draft state. We also set the invoice date as the odoo default only sets the next invoice date when a invoice is posted.
        """
        if self.next_invoice_date and self.next_invoice_date <= fields.Date.today():
            self._update_next_invoice_date()
        return

    def _get_subscription_payment_exception_condition(self):
        """ Return a boolean if we agree that the payment_exception should be reset.
        This is needed for being able to inherit easily for other use cases than implemented by now.
        """
        res = super()._get_subscription_payment_exception_condition()
        return True
