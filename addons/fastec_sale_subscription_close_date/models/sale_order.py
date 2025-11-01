from odoo import fields, models

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def set_close(self, close_reason_id=None, renew=False, end_date=None):
        """
        Close subscriptions
        :param int close_reason_id:  id of the sale.order.close.reason
        :param date end_date:        date when the subscription should be churned
        :return: True
        """
        values = {}
        if not end_date or end_date <= fields.Date.context_today(self):
            self._set_closed_state(renew)
        if end_date or self.end_date:
            values['end_date'] = end_date or self.end_date
            self.update(values)
        if close_reason_id or self.close_reason_id:
            values['close_reason_id'] = close_reason_id or self.close_reason_id.id
            self.update(values)
        else:
            renew_close_reason_id = self.env.ref('sale_subscription.close_reason_renew').id
            end_of_contract_reason_id = self.env.ref('sale_subscription.close_reason_end_of_contract').id
            close_reason_unknown_id = self.env.ref('sale_subscription.close_reason_unknown').id
            for sub in self:
                if renew:
                    close_reason_id = renew_close_reason_id
                elif sub.end_date and sub.end_date <= fields.Date.context_today(self):
                    close_reason_id = end_of_contract_reason_id
                else:
                    close_reason_id = close_reason_unknown_id
                sub.update(dict(**values, close_reason_id=close_reason_id))
        return True
      