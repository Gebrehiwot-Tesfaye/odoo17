from odoo import models


class MailThread(models.AbstractModel):
    _inherit = 'mail.thread'

    def _message_auto_subscribe_notify(self, partner_ids, template):
        # Suppress all outgoing mails for auto-subscription (e.g. "You have been assigned to ...")
        return super(MailThread, self.with_context(mail_auto_subscribe_no_notify=True))._message_auto_subscribe_notify(
            partner_ids, template
        )
