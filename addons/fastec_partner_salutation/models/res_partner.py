from odoo import fields, models, api, _


class ResPartnerTitle(models.Model):
    _inherit = "res.partner.title"

    salutation = fields.Char(
        translate=True,
    )

class ResPartner(models.Model):
    _inherit = "res.partner"

    def get_xml_salutation(self):
        self.ensure_one()

        if self.is_company or not (
            self.name and self.name.strip() and self.title.salutation
        ):
            # Treat as company
            return _("Dear Sir or Madam")

        # Treat as private person
        return "{salutation} {name}".format(
            salutation=self.title.salutation,
            name=self.lastname if self.has_lastname() else self.name,
        )

    @api.model
    def has_lastname(self):
        # Check if the field lastname exists in self (res.partner)
        return "lastname" in self
