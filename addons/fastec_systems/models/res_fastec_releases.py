from odoo import fields, models, api, _

class Release(models.Model):
    _name = 'res.fastec.releases'
    _description = "Releases"

    display_name = fields.Char()
    release = fields.Char(string='Release')
    release_date = fields.Date(string='Release date')
    end_of_software_maintenance_internal = fields.Date(string='End of software maintenance (internal)')
    end_of_software_maintenance_external = fields.Date(string='End of software maintenance (external)')
