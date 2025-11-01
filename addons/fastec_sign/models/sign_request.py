from odoo import fields, models, _


class SignRequest(models.Model):
    _inherit = 'sign.request'

    tenant_id = fields.Many2one(
        comodel_name='res.tenant'
    )

class SignSendRequest(models.TransientModel):
    _inherit = 'sign.send.request'

    tenant_id = fields.Many2one(
        comodel_name='res.tenant'
    )

    def create_request(self):
        sign_request = super(SignSendRequest, self).create_request()
        if self.tenant_id:
            sign_request.tenant_id = self.tenant_id
        return sign_request
