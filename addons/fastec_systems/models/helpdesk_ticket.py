from odoo import fields, models, api, _

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'
    
    commercial_partner_id = fields.Many2one(
        'res.partner',
        compute='_compute_commercial_partner',
        store=True
    )

    fastec_system_id = fields.Many2one(
        comodel_name='res.fastec.systems',
        string='System',
        tracking=True,
        domain="[('partner_id', '=', commercial_partner_id), ('active', '=', True)]"
    )
    release_id = fields.Many2one(
        comodel_name='res.fastec.releases',
        string='Release',
        ondelete='set null'
    )    
    mc_type = fields.Char(string="MC type")

    @api.depends('partner_id')
    def _compute_commercial_partner(self):
        for rec in self:
            rec.commercial_partner_id = rec.partner_id.commercial_partner_id

    @api.model
    def create(self, vals):
        if vals.get('partner_id'):
            partner = self.env['res.partner'].browse(vals['partner_id'])
            vals['commercial_partner_id'] = partner.commercial_partner_id.id
        if vals.get('fastec_system_id'):
            system = self.env['res.fastec.systems'].browse(vals['fastec_system_id'])
            vals['mc_type'] = system.mc_type
            if not vals.get('release_id'):
                vals['release_id'] = system.release_id
        return super().create(vals)

    def write(self, vals):
        if 'partner_id' in vals:
            partner = self.env['res.partner'].browse(vals['partner_id'])
            vals['commercial_partner_id'] = partner.commercial_partner_id.id

        if 'fastec_system_id' in vals:
            if vals['fastec_system_id']:
                system = self.env['res.fastec.systems'].browse(vals['fastec_system_id'])
                vals['mc_type'] = system.mc_type

                for record in self:
                    if not record.release_id and 'release_id' not in vals:
                        vals['release_id'] = system.release_id.id if system.release_id else False
            else:
                vals['mc_type'] = False
                vals['release_id'] = False

        return super().write(vals)

    @api.onchange('fastec_system_id')
    def _onchange_system_id(self):
        if self.fastec_system_id:
            self.mc_type = self.fastec_system_id.mc_type
            self.release_id = self.fastec_system_id.release_id
        else:
            self.mc_type = False
            self.release_id = False
    
    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        for rec in self:
            if rec.partner_id:
                rec.commercial_partner_id = rec.partner_id.commercial_partner_id
            else:
                rec.commercial_partner_id = False
            rec._update_fastec_system()

    @api.onchange('commercial_partner_id')
    def _onchange_commercial_partner_id(self):
        for rec in self:
            rec._update_fastec_system()

    def _update_fastec_system(self):
        for rec in self:
            if rec.commercial_partner_id:
                systems = self.env['res.fastec.systems'].search([
                    ('partner_id', '=', rec.commercial_partner_id.id),
                    ('active', '=', True)
                ])

                if rec.fastec_system_id in systems:
                    continue

                if len(systems) == 1:
                    rec.fastec_system_id = systems[0]
                else:
                    rec.fastec_system_id = False
            else:
                rec.fastec_system_id = False