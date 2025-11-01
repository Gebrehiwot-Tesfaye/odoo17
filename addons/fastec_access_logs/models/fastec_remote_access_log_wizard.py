from odoo import models, fields, api

class RemoteAccessLogWizard(models.TransientModel):
    _name = 'fastec.remote.access.log.wizard'
    _description = 'Remote Access Log Wizard'

    commercial_partner_id = fields.Many2one(
        'res.partner',
        compute='_compute_commercial_partner',
        store=True
    )

    log_id = fields.Integer()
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
    
    def action_save_log(self):
        if self.log_id:
            log = self.env['fastec.remote.access.log'].browse(self.log_id)
            log.write({
                'comodel_name': self.comodel_name,
                'comodel_id': self.comodel_id,
                'user_id': self.user_id.id,
                'from_time': self.from_time,
                'to_time': self.to_time,
                'date': self.date,
                'purpose': self.purpose,
                'system_id': self.system_id.id,
                'tenant_id': self.tenant_id.id,
                'requested_by': self.requested_by.id,
            })
        else:
            self.env['fastec.remote.access.log'].create({
                'comodel_name': self.comodel_name,
                'comodel_id': self.comodel_id,
                'user_id': self.user_id.id,
                'from_time': self.from_time,
                'to_time': self.to_time,
                'date': self.date,
                'purpose': self.purpose,
                'system_id': self.system_id.id,
                'tenant_id': self.tenant_id.id,
                'requested_by': self.requested_by.id,
            })
        
        return {'type': 'ir.actions.act_window_close'}

    @api.depends('requested_by')
    def _compute_commercial_partner(self):
        for rec in self:
            rec.commercial_partner_id = rec.requested_by.commercial_partner_id

    @api.onchange('requested_by')
    def _onchange_requested_by(self):
        if self.requested_by:
            if not self.requested_by:
                commercial_partner_id = False
            else:
                commercial_partner_id = self.requested_by.commercial_partner_id

    @api.onchange('commercial_partner_id')
    def _onchange_commercial_partner_id(self):
        if self.commercial_partner_id:
            systems = self.env['res.fastec.systems'].search([
                ('partner_id', '=', self.commercial_partner_id.id),
                ('active', '=', True)
            ])

            tenants = self.env['res.tenant'].search([
                ('partner_id', '=', self.commercial_partner_id.id),
                ('active', '=', True)
            ])
            
            if self.system_id not in systems:
                if len(systems) == 1:
                    self.system_id = systems[0]
                else:
                    self.system_id = False

            if self.tenant_id not in tenants:
                if len(tenants) == 1:
                    self.tenant_id = tenants[0]
                else:
                    self.tenant_id = False
            