from odoo import fields, models, api, _

class System(models.Model):
    _name = 'res.fastec.systems'
    _description = "Systems"

    display_name = fields.Char()
    code = fields.Char(string='System')
    designation = fields.Char(string='Designation')
    active = fields.Boolean(default=True)
    partner_id = fields.Many2one(
        comodel_name='res.partner',
        string='Partner',
        ondelete='set null',
        domain="[('is_company', '=', True)]",
    )
    release_id = fields.Many2one(
        comodel_name='res.fastec.releases',
        string='Release',
        ondelete='set null'
    )
    mc_type = fields.Char(string="MC type")
    myfastec_link = fields.Char(string="myFASTEC Link", compute='get_myFASTEC_link', store=False)

    @api.model
    def create(self, vals):
        system = super().create(vals)
        if system.partner_id:
            system.partner_id.system_ids = [(4, system.id)]
        system.display_name = system.code
        return system

    def write(self, vals):
        for system in self:
            old_partner = system.partner_id
            res = super(System, system).write(vals)
            new_partner = system.partner_id
            if 'partner_id' in vals:
                if old_partner and old_partner != new_partner:
                    old_partner.system_ids = [(3, system.id)]
                if new_partner and new_partner != old_partner:
                    new_partner.system_ids = [(4, system.id)]
            return res

    def unlink(self):
        for system in self:
            if system.partner_id:
                system.partner_id.system_ids = [(3, system.id)]
        return super().unlink()

    # tickets
    helpdesk_ticket_count = fields.Integer(
        string='Ticket Count',
        compute='_compute_helpdesk_ticket_count',
    )

    def _compute_helpdesk_ticket_count(self):
        for record in self:
            record.helpdesk_ticket_count = self.env['helpdesk.ticket'].search_count([('fastec_system_id', '=', record.id)])

    def action_view_helpdesk_tickets(self):
        action = self.env['ir.actions.act_window']._for_xml_id('sale.act_res_partner_2_sale_order')
        action['domain'] = [('system_id', '=', self.id)]
        return action

    @api.depends('code')
    def get_myFASTEC_link(self):
        base_url = "https://myfastec.fastec.local/systems/"
        for rec in self:
            if rec.code:
                rec.myfastec_link = f"{base_url}{rec.code}"
            else:
                rec.myfastec_link = ''