from odoo import models


class MailMail(models.AbstractModel):
    _inherit = 'mail.mail'

    def _prepare_outgoing_list(self, recipients_follower_status=None):
        """
        Add header for csa complience. The List-Unsubscripe is already added by default.

        https://certified-senders.org/wp-content/uploads/2017/08/CSA-Aufnahmekriterien.pdf
        """
        email_list = super()._prepare_outgoing_list(recipients_follower_status)
        if not self.res_id or not self.mailing_id:
            return email_list
        for email_values in email_list:
            email_values['headers'].update({
                'X-CSA-Complaints': 'csa-complaints@eco.de'
            })
        return email_list
