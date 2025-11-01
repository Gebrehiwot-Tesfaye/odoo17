from odoo import fields, models, api, _

class Tag(models.Model):
    _name = 'res.fastec.tags'
    _description = "Tags"

    display_name = fields.Char()
    relation_type = fields.Char(string='Relation type')
    description = fields.Char(string='Description')

