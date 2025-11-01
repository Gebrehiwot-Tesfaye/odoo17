from odoo import http, _
from odoo.http import request
from markupsafe import Markup
from odoo.osv.expression import OR, AND
from odoo.addons.portal.controllers import portal

class CustomerPortal(portal.CustomerPortal):
    
    def _prepare_fastec_sale_portal_rendering_values(self, date_begin=None, date_end=None, sortby=None, search=None, search_in='content'):
        values = super(CustomerPortal, self)._prepare_portal_layout_values()
        domain = []

        searchbar_sortings = {
            'date': {'label': _('Date'), 'order': 'date desc'},
            'name': {'label': _('Ticket'), 'order': 'id'},
            'partner': {'label': _('Assigned'), 'order': 'partner_id'},
        }
        searchbar_inputs = {
            'content': {'input': 'content', 'label': Markup(_('Search <span class="nolabel"> (in Content)</span>'))},
            'partner': {'input': 'partner', 'label': _('Search in Assigned')},
        }

        # default sort by value
        if not sortby:
            sortby = 'date'
        order = searchbar_sortings[sortby]['order']

        # search
        if search and search_in:
            search_domain = []
            if search_in == 'content':
                search_domain = OR([search_domain, ['|', ('name', 'ilike', search), ('description', 'ilike', search)]])
            if search_in == 'partner':
                assignees = request.env['res.partner'].sudo()._search([('name', 'ilike', search)])
                search_domain = OR([search_domain, [('partner_id', 'in', assignees)]])
            domain = AND([domain, search_domain])

        partner = request.env.user.partner_id
        Ticket = request.env['helpdesk.ticket']

        # 1. Eigene Tickets (genau dieser Partner)
        my_tickets_domain = AND([domain, [('partner_id', '=', partner.id)]])
        my_tickets = request.env['helpdesk.ticket'].search(my_tickets_domain, order=order)

        # 2. Andere Tickets aus der Firma oder den untergeordneten Kontakten
        other_tickets_domain = AND([domain, [('partner_id', '!=', partner.id),
            '|',
            ('partner_id', 'child_of', partner.id),
            ('partner_id.commercial_partner_id', '=', partner.commercial_partner_id.id)]])
        other_tickets = request.env['helpdesk.ticket'].search(other_tickets_domain, order=order)

        # Kombinieren: eigene zuerst
        all_tickets = my_tickets + other_tickets

        values.update({
            'date': date_begin,
            'grouped_tickets': [all_tickets],
            'page_name': 'ticket',
            'default_url': '/tickets',
            'searchbar_sortings': searchbar_sortings,
            'searchbar_filters': None,
            'searchbar_inputs': searchbar_inputs,
            'searchbar_groupby': None,
            'sortby': sortby,
            'groupby': 'none',
            'search_in': search_in,
            'search': search,
            'filterby': 'all',
            'tickets_count': len(all_tickets)
        })
        return values

    @http.route(['/tickets'], type='http', auth="user", website=True)
    def portal_my_fastec_tickets(self, date_begin=None, date_end=None, sortby=None, search=None, search_in='content', **kw):
        values = self._prepare_fastec_sale_portal_rendering_values(date_begin, date_end, sortby, search, search_in)
        return request.render("fastec_tickets.portal_my_fastec_tickets", values)
    