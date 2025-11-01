from odoo import fields, models, api
from odoo.tools.translate import _

class Partner(models.Model):
    _inherit = 'res.partner'

    purchase_customer_number = fields.Char(string='Customer Number')
    # person
    gender = fields.Selection(
        selection=[
            ('m', _('Male')),
            ('f', _('Female')),
            ('d', _('Diverse')),
        ],
        string='Gender',
    )
    tags = fields.Many2many(
        string="Tags",
        comodel_name='res.fastec.tags',
        relation='res_partner_partner_tag_rel',
        column1='partner_id',
        column2='tag_id',
    )
    last_pva_login = fields.Date(string="Last PVA login")
    #region Tags boolean fields
    newsletter = fields.Boolean()
    is_pva_user = fields.Boolean()
    is_fastec4you_user = fields.Boolean()

    TAG_SYNC_CONFIG = {
        'newsletter': 'Send MM',
        'is_pva_user': 'pvaPRO_doNotUse',
        'is_fastec4you_user': 'F4YOU',
    }
    #endregion

    # company
    myfastec_link = fields.Char(string='myFASTEC Systemlink')
    status = fields.Many2many(
        string='Adressstatus',
        comodel_name='res.fastec.tags',
        relation='res_partner_partner_status_rel',
        column1='partner_id',
        column2='status_id',
    )
    product_status = fields.Many2many(
        string='Produktstatus',
        comodel_name='res.fastec.tags',
        relation='res_partner_partner_product_status_rel',
        column1='partner_id',
        column2='status_id',
    )
    primary_contact = fields.Many2one(
        comodel_name='res.partner',
        string='Primary contact',
        tracking=True,
        ondelete='set null',
    )
    revenue = fields.Float(string='Revenue', default=0.00)
    account_rating_code = fields.Char(string='Account rating code')
    last_order = fields.Date(string='Last order')
    active_maintanance_contracts = fields.Float(string='Active maintanance contracts', default=0.00)
    orders_twelve_months = fields.Float(string='Orders twelve months', default=0.00)
    ticket_portal = fields.Boolean("Tickets Portal")
    is_automotive = fields.Boolean("Automotive")
    is_aerospace = fields.Boolean("Aerospace")

    @api.model
    def create(self, vals):
        if 'parent_id' in vals:
            parent = self.env['res.partner'].browse(vals['parent_id'])
            if parent and 'user_id' not in vals:
                vals['user_id'] = parent.user_id.id
        return super(Partner, self).create(vals)

    def write(self, vals):
        # check if parent has been changed
        if 'parent_id' in vals:
            parent = self.env['res.partner'].browse(vals['parent_id'])
            if parent:
                vals['user_id'] = parent.user_id.id
        # check if user is being changed on parent
        if 'user_id' in vals:
            for partner in self:
                child_partners = self.env['res.partner'].search([('parent_id', '=', partner.id)])
                if child_partners:
                    child_partners.write({'user_id': vals['user_id']})
        return super(Partner, self).write(vals)

    def _avatar_get_placeholder_path(self):
        if self.type == 'invoice':
            return "fastec_contact/static/img/invoice_icon.svg"
        if self.type == 'followup':
            return "fastec_contact/static/img/followup_icon.svg"
        if self.type == 'delivery':
            return "fastec_contact/static/img/delivery_icon.svg"
            
        if self.is_company:
            return "fastec_contact/static/img/company.svg"
        if not self.is_company:
            return "fastec_contact/static/img/person.svg"
        return super()._avatar_get_placeholder_path()

    def _sync_tag(self, bool_field_name, tag_name):
        tag = self.env['res.fastec.tags'].search([('display_name', '=', tag_name)], limit=1)
        if not tag:
            return  # Tag existiert nicht
        for rec in self:
            bool_value = getattr(rec, bool_field_name, False)
            if bool_value and tag not in rec.tags:
                rec.tags |= tag
            elif not bool_value and tag in rec.tags:
                rec.tags -= tag

    @api.constrains(*TAG_SYNC_CONFIG.keys())
    def _constrain_sync_tags(self):
        for field, tag_name in self.TAG_SYNC_CONFIG.items():
            self._sync_tag(field, tag_name)

    def _update_is_fastec4you_user(self):
        portal_group = self.env.ref('base.group_portal')
        for partner in self:
            partner.is_fastec4you_user = any(portal_group in user.groups_id for user in partner.user_ids)
