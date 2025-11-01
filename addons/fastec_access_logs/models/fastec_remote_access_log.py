from odoo import fields, models, api, _

class RemoteAccessLog(models.Model):
    _name = 'fastec.remote.access.log'
    _description = "Remote Access Log"

    commercial_partner_id = fields.Many2one(
        'res.partner',
        compute='_compute_commercial_partner',
        store=True
    )

    date = fields.Date(required=True)
    system_id = fields.Many2one(
        comodel_name='res.fastec.systems',
        ondelete='set null',
        domain="[('partner_id', '=', commercial_partner_id), ('active', '=', True)]",
    )
    tenant_id = fields.Many2one(
        comodel_name='res.tenant',
        ondelete='set null',
        domain="[('partner_id', '=', commercial_partner_id), ('active', '=', True)]",
    )
    from_time = fields.Datetime(required=True)
    to_time = fields.Datetime(required=True)
    user_id = fields.Many2one(
        comodel_name='res.users',
        string='Employee',
        required=True,
    )
    purpose = fields.Text(required=True)
    requested_by = fields.Many2one(
        comodel_name='res.partner',
        string='Requested by',
        required=True,
    )
    comodel_name = fields.Char(required=True)
    comodel_id = fields.Integer(required=True)

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        res['date'] = fields.Date.today()
        res['from_time'] = fields.Datetime.now()
        res['user_id'] = self.env.user.id
        return res

    def action_open_remote_access_log(self):
        self.ensure_one()
        return {
            'name': 'Remote Access Log',
            'type': 'ir.actions.act_window',
            'res_model': 'fastec.remote.access.log.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_log_id': self.id,
                'default_comodel_name': self.comodel_name,
                'default_comodel_id': self.comodel_id,
                'default_date': self.date,
                'default_system_id': self.system_id.id,
                'default_user_id': self.user_id.id,
                'default_purpose': self.purpose,
                'default_requested_by': self.requested_by.id,
                'default_from_time': self.from_time,
                'default_to_time': self.to_time,
            }
        }

    @api.depends('requested_by')
    def _compute_commercial_partner(self):
        for rec in self:
            rec.commercial_partner_id = rec.requested_by.commercial_partner_id

    @api.onchange('requested_by')
    def _onchange_requested_by(self):
        if self.requested_by:
            self.commercial_partner_id = self.requested_by.commercial_partner_id
        else:
            self.commercial_partner_id = False