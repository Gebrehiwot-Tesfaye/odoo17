from odoo import http, _
from odoo.http import request
from markupsafe import Markup
from odoo.osv.expression import OR, AND
from odoo.addons.portal.controllers import portal

class CustomerPortal(portal.CustomerPortal):
    
    def _prepare_fastec_use_case_values(self):
        values = super(CustomerPortal, self)._prepare_portal_layout_values()

        use_case_feed = request.env['fastec.community.feed'].search([('name', '=', 'use_case')], limit=1)
        user_report_feed = request.env['fastec.community.feed'].search([('name', '=', 'user_report')], limit=1)
        feed_ids = use_case_feed.ids + user_report_feed.ids
        
        allPosts = request.env['fastec.community.post'].search([
            ('feed_ids', 'in', feed_ids),
            ('status', '=', 'published')
        ], order="publish_date desc, id desc",)
        useCases = request.env['fastec.community.post'].search([('feed_ids', 'in', use_case_feed.ids), ('status', '=', 'published')], order="publish_date desc, id desc",)
        userReports = request.env['fastec.community.post'].search([('feed_ids', 'in', user_report_feed.ids), ('status', '=', 'published')], order="publish_date desc, id desc",)

        industries = request.env['res.partner.industry'].search([('id', 'in', allPosts.mapped('industry_ids').ids)])
        feedTypes = request.env['fastec.community.feed'].search([('name', 'in', ['use_case', 'user_report'])])

        values["useCases"] = useCases
        values["userReports"] = userReports
        values["allPosts"] = allPosts
        values["industries"] = industries
        values["types"] = feedTypes
        return values
    
    def _prepare_fastec_community_post_value(self, use_case_id, valueName='value'):
        values = super(CustomerPortal, self)._prepare_portal_layout_values()
        post = request.env['fastec.community.post'].browse(use_case_id)
        if not post.exists():
            return request.not_found()
        values['post'] = post
        return values

    @http.route(['/use-cases'], type='http', auth="public", website=True)
    def portal_fastec_community_post(self, **kw):
        values = self._prepare_fastec_use_case_values()
        return request.render("fastec_community.portal_fastec_community_post", values)
    
    @http.route(['/use-cases/<int:post_id>', '/news/<int:post_id>'], type='http', auth='public', website=True)
    def portal_fastec_community_post_detail(self, post_id, **kw):
        values = self._prepare_fastec_community_post_value(post_id)
        return request.render("fastec_community.portal_fastec_community_post_detail", values)

    def _prepare_fastec_community_news_feeds(self, limit=None):
        values = super(CustomerPortal, self)._prepare_portal_layout_values()

        news_feed = request.env['fastec.community.feed'].search([('name', '=', 'news')], limit=1)

        news = request.env['fastec.community.post'].search(
            [('feed_ids', 'in', news_feed.ids), ('status', '=', 'published')],
            order="publish_date desc, id desc",
            limit=limit and int(limit) or None)
        
        values['news'] = news
        return values
        
    @http.route(['/news'], type='http', auth='public', website=True)
    def portal_fastec_community_news_feeds(self, **kw):
        values = self._prepare_fastec_community_news_feeds()
        return request.render("fastec_community.portal_layout_community_news", values)