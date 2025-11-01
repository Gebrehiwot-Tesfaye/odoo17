import csv
import io
from calendar import monthrange
from datetime import date, datetime
from typing import Any, List
from collections import defaultdict
import logging

_logger = logging.getLogger(__name__)

from odoo import _, http
from odoo.http import Response, content_disposition, request


def to_text(source):
    """Generates a text value (an instance of text_type) from an arbitrary
    source.

    * False and None are converted to empty strings
    * text is passed through
    * bytes are decoded as UTF-8
    * rest is textified via the current version's relevant data model method
    """
    if source is None or source is False:
        return ""

    return source.decode("utf-8") if isinstance(source, bytes) else str(source)


class ExportRow:
    """Export row class"""

    SUPPORTED_NUMBER_OF_CHILDREN = 9


    def __init__(self, move_line=None):
        self.move_line = move_line

    @classmethod
    def get_header_values(cls) -> List[str]:
        """Returns values for header row"""
        res = [
                "Konto Soll", "Konto Haben", "Buchungstext", "Belegnummer", "Belegdatum", "Umsatz", "Kostenstelle Soll",
                "Kostenstelle Haben", "Kostentraeger Soll", "Kostentraeger Haben", "USER_DatumVon", "USER_DatumBis",
                "Zahlungskondition"
               ]
        return res

    # def get_row_values(self, analytic_accounts) -> List[Any]:
    #     """Returns values for value row"""
    #     partner_account_receivable_code = self.move_line.partner_id.commercial_partner_id.property_account_receivable_id.code
    #
    #     res = [
    #         partner_account_receivable_code,  # account payable
    #         self.move_line.account_id.code,  # account receivable
    #         'Rechnung',  # name
    #         self.move_line.move_name,  # move name
    #         self.move_line.move_id.date,  # invoice date
    #         "{:.2f}".format(self.move_line.price_total), # debit / credit (amount)
    #         self._get_account('kostenstelle', analytic_accounts),  # analytic distribution: use account from plan 'Kostenstelle'
    #         self._get_account('kostenstrager', analytic_accounts),  # analytic distribution: use account from plan 'Kostenträger'
    #         self._get_account('kostenstelle', analytic_accounts),  # analytic distribution: use account from plan 'Kostenstelle'
    #         self._get_account('kostenstrager', analytic_accounts),  # analytic distribution: use account from plan 'Kostensträge'
    #         self.move_line.deferred_start_date or self.move_line.move_id.delivery_date,  # deferred_start_date
    #         self.move_line.deferred_end_date or self.move_line.move_id.delivery_date,  # deferred_end_date
    #         self._get_payment_term_code()  # payment term code
    #     ]
    #     return res

    def _get_payment_term_code(self):
        payment_terms = self.move_line.move_id.invoice_payment_term_id
        if not payment_terms:
            return ''
        return str(payment_terms.code)

    def _get_account(self, plan, analytic_accounts):
        accounts = analytic_accounts.get(plan)
        if not accounts:
            return ''

        assigned_accounts_ids = self.move_line.analytic_distribution.keys() if self.move_line.analytic_distribution else []
        if not assigned_accounts_ids:
            return ''

        account_ids = set()
        for value in assigned_accounts_ids:
            ids = value.split(',')
            account_ids.update(map(int, ids))

        assigned_accounts = accounts.filtered(lambda a: a.id in account_ids)
        if not assigned_accounts:
            return ''

        # Normalize, strip, and sort codes
        return ', '.join(sorted(
            (a.code or '').strip() for a in assigned_accounts if a.code
        ))


class ChildrenExport(http.Controller):
    """Exporter of employees children data"""

    KOSTENSTRAGER_PLAN_ID = 2
    KOSTENSTELLE_PLAN_ID = 3

    @property
    def content_type(self):
        """Content type for http response"""
        return "text/csv;charset=utf8"

    @http.route("/web/account/sage_export/", type="http", auth="user")
    def index_csv(self, year=None, month=None):
        """Returns CSV export file with children of employees matching params"""
        year = int(year)
        month = int(month)
        data = self._get_sage_data(year, month)
        response_data = self._from_data_to_csv(data)
        return self._make_response_with_data(response_data, year, month)

    def _get_sage_data(self, year, month):
        date_start = datetime.min.replace(year=year, month=month)

        date_end = datetime.max.replace(year=year, month=month, day=monthrange(year, month)[1])

        account_moves = request.env['account.move'].search([
            ('move_type', 'in', ('out_invoice', 'out_refund')),
            ('state', '=', 'posted'),
            ('invoice_date', '>=', date_start),
            ('invoice_date', '<=', date_end),
        ])
        return [ExportRow(account_move_line) for account_move_line in account_moves.invoice_line_ids.filtered(lambda x: x.price_total != 0.0)]

    def _from_data_to_csv(self, data):
        """CSV writer."""
        fp = io.StringIO()
        writer = csv.writer(fp, quoting=0, delimiter=";")
        writer.writerow(ExportRow.get_header_values())

        analytic_accounts = self._get_analytic_accounts()
        grouped_rows = {}

        for row in data:
            move_line = row.move_line

            key = (
                move_line.partner_id.commercial_partner_id.property_account_receivable_id.code,
                move_line.account_id.code,
                'Rechnung',
                move_line.move_name,
                move_line.move_id.date,
                row._get_account('kostenstelle', analytic_accounts),
                row._get_account('kostenstrager', analytic_accounts),
                row._get_account('kostenstelle', analytic_accounts),
                row._get_account('kostenstrager', analytic_accounts),
                move_line.deferred_start_date or move_line.move_id.delivery_date,
                move_line.deferred_end_date or move_line.move_id.delivery_date,
                row._get_payment_term_code(),
            )

            is_credit_note = move_line.move_id.move_type in ('out_refund',)
            amount = (-1 if is_credit_note else 1) * move_line.price_total

            if key in grouped_rows:
                grouped_rows[key] += amount
            else:
                grouped_rows[key] = amount

        for key, total_amount in grouped_rows.items():
            row = list(key[:5]) + ["{:.2f}".format(total_amount).replace('.', ',')] + list(key[5:])
            # Escape spreadsheet-triggering characters
            for i, value in enumerate(row):
                if isinstance(value, str) and value.startswith(("=", "-", "+")):
                    row[i] = f"{value}"
            writer.writerow([to_text(v) for v in row])

        return fp.getvalue()

    def _make_response_with_data(self, data, year, month):
        """Returns http response with data"""
        filename = self._get_filename(year, month)

        return request.make_response(
            data,
            headers=[
                ("Content-Disposition", content_disposition(filename)),
                ("Content-Type", self.content_type),
            ],
            cookies={"fileToken": "0"},
        )

    @staticmethod
    def _get_filename(year, month):
        """Returns file name of export"""
        return f"sage_export_{year}_{month}.csv".replace(" ", "_")

    def _get_analytic_accounts(self):
        AnalyticAccount = request.env['account.analytic.account']
        analytic_accounts = AnalyticAccount.search(
            [('plan_id', 'in', [self.KOSTENSTRAGER_PLAN_ID, self.KOSTENSTELLE_PLAN_ID])]
        )
        analytic_accounts_grouped = defaultdict(lambda: AnalyticAccount)
        for analytic_account in analytic_accounts:
            group = 'kostenstelle' if analytic_account.plan_id.id == self.KOSTENSTELLE_PLAN_ID else 'kostenstrager'
            analytic_accounts_grouped[group] |= analytic_account

        return analytic_accounts_grouped
