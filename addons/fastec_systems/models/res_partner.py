from odoo import fields, models, api, _


class Partner(models.Model):
    _inherit = 'res.partner'

    system_ids = fields.Many2many(
        string='Systems',
        comodel_name='res.fastec.systems',
        relation='system_partner_rel',
        column1='partner_id',
        column2='system_id',
    )

    @api.model
    def create(self, vals):
        partner = super().create(vals)
        if isinstance(vals, list):
            return partner
        if vals.get('system_ids'):
            for command in vals['system_ids']:
                if command[0] == 4:  # (4, ID) = link existing system
                    system = self.env['res.fastec.systems'].browse(command[1])
                    system.partner_id = partner
        return partner

    def write(self, vals):
        if 'system_ids' in vals:
            for partner in self:
                old_systems = partner.system_ids
                res = super().write(vals)
                new_systems = partner.system_ids

                removed = old_systems - new_systems
                added = new_systems - old_systems

                for system in removed:
                    if system.partner_id == partner:
                        system.partner_id = False

                for system in added:
                    system.partner_id = partner

                return res
        return super().write(vals)

    def unlink(self):
        for partner in self:
            systems = self.env['res.fastec.systems'].search([('partner_id', '=', partner.id)])
            systems.write({'partner_id': False})
        return super().unlink()
