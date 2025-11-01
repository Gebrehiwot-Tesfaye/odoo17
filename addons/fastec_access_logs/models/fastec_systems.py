from odoo import models, fields, api

class FastecSystem(models.Model):
    _inherit = 'res.fastec.systems'

    remote_access_log_ids = fields.One2many(
        'fastec.remote.access.log',
        compute='_compute_remote_access_log_ids',
        string='Remote Access Logs'
    )

    def _compute_remote_access_log_ids(self):
        RemoteLog = self.env['fastec.remote.access.log']
        for system in self:
            logs = RemoteLog.search([('system_id', '=', system.id)])
            system.remote_access_log_ids = logs