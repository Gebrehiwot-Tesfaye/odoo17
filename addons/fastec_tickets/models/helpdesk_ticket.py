from odoo import fields, models, api, _

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'
    
    myfastec_ticket = fields.Integer(string="myFASTEC Ticket")
    myfastec_ticket_link = fields.Char(string="myFASTEC Ticket Link", compute='get_myFASTEC_ticket_link', store=False)
    myfastec_time_booking_link = fields.Char(string="Time booking Link")
    bathurst_link = fields.Char(string="Bathurst Link")
    date = fields.Date(string="Date")
    tenant_id = fields.Many2one(
        comodel_name='res.tenant',
        string='Tenant',
        tracking=True,
        domain="[('partner_id', '=', commercial_partner_id), ('active', '=', True)]"
    )

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        res['date'] = fields.Date.today()
        return res

    def write(self, vals):
        if 'myfastec_ticket' in vals:
            base_url = "https://myfastec.fastec.local/timeBookings?supportTicket="
            if vals['myfastec_ticket']:
                vals['myfastec_time_booking_link'] = f"{base_url}{vals['myfastec_ticket']}"

        return super().write(vals)

    @api.onchange('commercial_partner_id')
    def _onchange_commercial_partner_id(self):
        if self.commercial_partner_id:
            tenants = self.env['res.tenant'].search([
                ('partner_id', '=', self.commercial_partner_id.id),
                ('active', '=', True)
            ])
            
            if self.tenant_id in tenants:
                return
            
            if len(tenants) == 1:
                self.tenant_id = tenants[0]
            else:
                self.tenant_id = False

    @api.depends('myfastec_ticket')
    def get_myFASTEC_ticket_link(self):
        base_url = "https://myfastec.fastec.local/tickets/"
        for rec in self:
            if rec.myfastec_ticket:
                rec.myfastec_ticket_link = f"{base_url}{rec.myfastec_ticket}"
            else:
                rec.myfastec_ticket_link = ''

    @api.onchange('myfastec_ticket')
    def _onchange_myfastec_ticket(self):
        base_url = "https://myfastec.fastec.local/timeBookings?supportTicket="
        for rec in self:
            if rec.myfastec_ticket:
                rec.myfastec_time_booking_link = f"{base_url}{rec.myfastec_ticket}"