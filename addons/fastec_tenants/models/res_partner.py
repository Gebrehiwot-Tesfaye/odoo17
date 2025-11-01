from odoo import fields, models, api, _


class Partner(models.Model):
    _inherit = 'res.partner'

    tenant_ids = fields.Many2many(
        string='Tenants',
        comodel_name='res.tenant',
        relation='tenant_partner_rel',
        column1='tenant_id',
        column2='partner_id',
    )

    @api.model
    def create(self, vals):
        partner = super().create(vals)
        if isinstance(vals, list):
            return partner
        if vals.get('tenant_ids'):
            for command in vals['tenant_ids']:
                if command[0] == 4:  # (4, ID) = link existing tenant
                    tenant = self.env['res.tenant'].browse(command[1])
                    tenant.partner_id = partner
        return partner

    def write(self, vals):
        if 'tenant_ids' in vals:
            for partner in self:
                old_tenants = partner.tenant_ids
                res = super().write(vals)
                new_tenants = partner.tenant_ids

                removed = old_tenants - new_tenants
                added = new_tenants - old_tenants

                for tenant in removed:
                    if tenant.partner_id == partner:
                        tenant.partner_id = False

                for tenant in added:
                    tenant.partner_id = partner

                return res
        return super().write(vals)

    def unlink(self):
        for partner in self:
            tenant = self.env['res.tenant'].search([('partner_id', '=', partner.id)])
            tenant.write({'partner_id': False})
        return super().unlink()
