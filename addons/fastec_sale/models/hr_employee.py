from odoo import api, models, fields


class Employee(models.Model):
    _inherit = 'hr.employee'

    quote = fields.Char(translate=True)
