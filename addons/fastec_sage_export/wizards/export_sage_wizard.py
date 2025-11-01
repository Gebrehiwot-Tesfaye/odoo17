from datetime import datetime
from urllib.parse import urlencode

from odoo import _, fields, models
from odoo.exceptions import UserError

MONTH_SELECTION = [
    ("1", "January"),
    ("2", "February"),
    ("3", "March"),
    ("4", "April"),
    ("5", "May"),
    ("6", "June"),
    ("7", "July"),
    ("8", "August"),
    ("9", "September"),
    ("10", "October"),
    ("11", "November"),
    ("12", "December"),
]


def get_year_selection():
    current_year = datetime.now().year
    years = list(
        zip(
            years_range := list(map(str, range(current_year - 5, current_year + 1))),
            years_range,
        )
    )
    return years


class ExportSageWizard(models.TransientModel):
    _name = "export.sage.wizard"
    _description = "Sage export"

    year = fields.Selection(get_year_selection(), default=str(datetime.now().year), required=True)
    month = fields.Selection(MONTH_SELECTION, string="Month", required=True)

    def export_sage(self):
        self.ensure_one()
        if not self.year or not self.month:
            raise UserError(_("Please, insert required fields!"))
        params = {
            "year": self.year,
            "month": self.month,
        }
        return {
            "name": "Sage Export",
            "type": "ir.actions.act_url",
            "url": f"/web/account/sage_export?{urlencode(params)}",
            "target": "self",
        }
