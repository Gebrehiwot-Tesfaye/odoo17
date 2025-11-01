from odoo import fields, models, _
from odoo.tools import format_date


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    product_description = fields.Html(
        string='Internal Notes',
        related='product_id.description'
    )

    should_be_indented = fields.Boolean(
        default=False
    )

    def _prepare_invoice_line(self, **optional_values):
        """
        Add additional line break.
        """
        self.ensure_one()
        res = super()._prepare_invoice_line(**optional_values)
        if 'deferred_end_date' in res:
            description = self.name
            if self.recurring_invoice:
                format_start = format_date(self.env, res['deferred_start_date'], lang_code=self.order_id.partner_invoice_id.lang)
                format_next = format_date(self.env, res['deferred_end_date'], lang_code=self.order_id.partner_invoice_id.lang)
                start_to_next = _("\n%s to %s", format_start, format_next)
                description = f"{description}\n{start_to_next}"
            res.update({
                'name': description,
            })
        return res


class SaleOrderTemplateLine(models.Model):
    _inherit = 'sale.order.template.line'

    should_be_indented = fields.Boolean(
        default=False
    )

    def _prepare_order_line_values(self):
        res = super()._prepare_order_line_values()
        res['should_be_indented'] = self.should_be_indented
        return res
