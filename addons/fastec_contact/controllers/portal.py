from odoo import http, _
from odoo.http import request
from markupsafe import Markup
from odoo.osv.expression import OR, AND
from odoo.addons.portal.controllers import portal

class CustomerPortal(portal.CustomerPortal):
        
    def _prepare_fastec_contact_value(self):
        values = super(CustomerPortal, self)._prepare_portal_layout_values()
        domain = []
        # request.env['res.partner']
        commercial_partner = request.env.user.partner_id.commercial_partner_id
        contacts = request.env['res.partner'].search([('commercial_partner_id', '=', commercial_partner.id)])

        values['commercial_partner'] = commercial_partner
        values['contacts'] = contacts
        return values

    @http.route(['/company'], type='http', auth='user', website=True)
    def portal_fastec_home_contact(self, **kw):
        values = self._prepare_fastec_contact_value()
        return request.render("fastec_contact.portal_fastec_contact", values)

    @http.route(['/contacts/save'], type='http', auth='user', methods=['POST'], website=True, csrf=True)
    def save_contact(self, **post):
        partner_id = post.get('partner_id')
        partner = request.env['res.partner'].sudo().browse(int(partner_id))
        current_user_partner = request.env.user.partner_id

        if (
            not partner.exists()
            or current_user_partner.commercial_partner_id.id != partner.commercial_partner_id.id
        ):
            return request.redirect('/home')

        partner.write({
            'firstname': post.get('firstname'),
            'lastname': post.get('lastname'),
            'phone': post.get('phone'),
            'mobile': post.get('mobile'),
            'email': post.get('email'),
            'function': post.get('function'),
            'newsletter': 'newsletter' in post,
        })

        return request.redirect('/home')

    @http.route(['/contacts/disable'], type='http', auth='user', methods=['POST'], website=True, csrf=True)
    def disable_contact(self, **post):
        contact_id = int(post.get('id'))
        contact = request.env['res.partner'].sudo().browse(contact_id)
        # Wieder Sicherheitscheck
        if contact.parent_id.id != request.env.user.partner_id.commercial_partner_id.id:
            return request.redirect('/home')
        values = {
            'active': False,
        }
        contact.sudo().write(values)
        return request.redirect('/home')  # Deine Hauptseite