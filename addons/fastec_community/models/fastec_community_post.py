from odoo import fields, models, api, _

class CommunityPost(models.Model):
    _name = 'fastec.community.post'
    _description = "Community Post"
    _rec_name = 'matchcode'

    feed_ids = fields.Many2many(
        string="Feed(s)",
        comodel_name='fastec.community.feed',
        relation='fastec_post_feed_rel',
        column1='post_id',
        column2='feed_id',
    )
    content_type = fields.Selection(
        selection=[
            ('html', _('HTML')),
            ('document_download', _('Document Download')),
            ('link', _('Link')),
        ]
    )
    matchcode = fields.Char(string="Matchcode", required=True, translate=True)
    title = fields.Text(string="Title", translate=True)
    subtitle = fields.Text(string="Subtitle", translate=True)
    industry_ids =  fields.Many2many(
        string='Industry(s)',
        comodel_name='res.partner.industry',
        relation='fastec_post_partner_industry_rel',
        column1='post_id',
        column2='partner_industry_id',
    )
    publish_date = fields.Date("Publish Date")
    author_id = fields.Many2one('hr.employee', string='Author Employee')
    author = fields.Char()
    status = fields.Selection([
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ], default='draft')

    link = fields.Char()
    content = fields.Html(string="Content", translate=True)
    company = fields.Char()
    company_partner = fields.Char()
    company_partner_position = fields.Char()
    company_partner_quote = fields.Text()
    document_id = fields.Many2one(
        comodel_name='documents.document',
        ondelete='set null',
    )
    preview_picture = fields.Image()
    button_label = fields.Char(translate=True)

    # region Hilfsfelder 
    is_content_type_html = fields.Boolean(compute='_compute_field_visibility_content_type')
    is_content_type_document_download = fields.Boolean(compute='_compute_field_visibility_content_type')
    is_content_type_link = fields.Boolean(compute='_compute_field_visibility_content_type')
    
    @api.depends('content_type')
    def _compute_field_visibility_content_type(self):
        for rec in self:
            rec.is_content_type_html = rec.content_type == 'html'
            rec.is_content_type_document_download = rec.content_type == 'document_download'
            rec.is_content_type_link = rec.content_type == 'link'
    # endregion

    @api.depends('author_id')
    def _set_author_from_author_id(self):
        for rec in self:
            rec.author = rec.author_id.name if rec.author_id else False