from odoo import models, fields, api

class ResUsers(models.Model):
    _inherit = 'res.users'

    @api.model
    def create(self, vals):
        user = super().create(vals)
        user.partner_id._update_is_fastec4you_user()
        return user

    def write(self, vals):
        res = super().write(vals)
        if 'groups_id' in vals:
            for user in self:
                user.partner_id._update_is_fastec4you_user()
        return res