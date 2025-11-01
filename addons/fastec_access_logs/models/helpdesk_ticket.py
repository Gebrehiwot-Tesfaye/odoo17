from odoo import models, fields, api

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    remote_access_log_ids = fields.One2many(
        'fastec.remote.access.log',
        compute='_compute_remote_access_log_ids',
        string='Remote Access Logs'
    )

    def _compute_remote_access_log_ids(self):
        RemoteLog = self.env['fastec.remote.access.log']
        for ticket in self:
            logs = RemoteLog.search([
                ('comodel_name', '=', 'helpdesk.ticket'),
                ('comodel_id', '=', ticket.id)
            ])
            ticket.remote_access_log_ids = logs
    
# Add Timer for remote access logs

    timer_running = fields.Boolean(default=False)
    timer_start_time = fields.Datetime()

    def action_add_remote_access_log_with_timer(self):
        for ticket in self:
            if not ticket.timer_running:
                ticket.timer_start_time = fields.Datetime.now()
                ticket.timer_running = True
            else:
                # Untestet
                start_time = ticket.timer_start_time
                end_time = fields.Datetime.now()
                ticket.timer_start_time = False
                ticket.timer_running = False
                return {
                    'name': 'Remote Access Log',
                    'type': 'ir.actions.act_window',
                    'res_model': 'timer.log.wizard',
                    'view_mode': 'form',
                    'target': 'new',
                    'context': {
                        'default_comodel_name': 'helpdesk.ticket',
                        'default_comodel_id': ticket.id,
                        'default_date': fields.Date.today(),
                        'default_system_id': ticket.system_id.id,
                        'default_user_id': self.env.user.id,
                        'default_purpose': None,
                        'default_requested_by': ticket.partner_id.id,
                        'default_from_time': start_time,
                        'default_to_time': end_time,
                    }
                }
    
    def action_add_remote_access_log(self):
        for ticket in self:
            return {
                'name': 'Remote Access Log',
                'type': 'ir.actions.act_window',
                'res_model': 'fastec.remote.access.log.wizard',
                'view_mode': 'form',
                'target': 'new',
                'context': {
                    'default_comodel_name': 'helpdesk.ticket',
                    'default_comodel_id': ticket.id,
                    'default_date': fields.Date.today(),
                    'default_system_id': ticket.fastec_system_id.id,
                    'default_user_id': self.env.user.id,
                    'default_purpose': None,
                    'default_requested_by': ticket.partner_id.id,
                    'default_from_time': fields.Datetime.now(),
                    'default_to_time': None,
                }
            }