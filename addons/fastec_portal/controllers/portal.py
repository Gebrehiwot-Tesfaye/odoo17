from odoo import http, _
from odoo.http import request
from markupsafe import Markup
from odoo.osv.expression import OR, AND
from odoo.addons.portal.controllers import portal
from werkzeug.utils import redirect

class CustomerPortal(portal.CustomerPortal):
    
    @http.route(['/home'], type='http', auth='user', website=True)
    def portal_fastec_home_contact(self, **kw):
        values = super(CustomerPortal, self)._prepare_fastec_community_news_feeds(3)

        my_data = request.env.user.partner_id
        company_salesperson_employee = my_data.commercial_partner_id.user_id.employee_id

        values['user'] = my_data
        values['salesperson'] = company_salesperson_employee
        values['showTickets'] = my_data.commercial_partner_id.ticket_portal
        return request.render("fastec_portal.home_portal", values)

    @http.route(['/my', '/my/home'], type='http', auth="user", website=True)
    def home(self, **kw):
        return redirect('/home')