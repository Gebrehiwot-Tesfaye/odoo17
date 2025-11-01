from odoo import fields, models, api, _

class CommunityPost(models.Model):
    _name = 'fastec.community.feed'
    _description = "Community Feed"
    _rec_name = 'description'

    name = fields.Char()
    description = fields.Char(translate=True)
    singular_description = fields.Char(translate=True)
    