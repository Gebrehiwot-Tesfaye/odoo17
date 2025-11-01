from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    minimum_term_id = fields.Many2one(
        comodel_name='sale.subscription.minimum.term',
        compute='_compute_minimum_term_id',
        string='Minimum Term',
        ondelete='restrict',
        readonly=False,
        store=True,
        index='btree_not_null',
        tracking=True
    )

    notice_term_id = fields.Many2one(
        comodel_name='sale.subscription.notice.term',
        compute='_compute_notice_term_id',
        string='Notice Term',
        ondelete='restrict',
        readonly=False,
        store=True,
        index='btree_not_null',
        tracking=True
    )

    @api.depends('plan_id')
    def _compute_minimum_term_id(self):
        for order in self:
            if order.plan_id and order.plan_id.minimum_term_id:
                order.minimum_term_id = order.plan_id.minimum_term_id

    @api.depends('plan_id')
    def _compute_notice_term_id(self):
        for order in self:
            if order.plan_id and order.plan_id.notice_term_id:
                order.notice_term_id = order.plan_id.notice_term_id


class SaleSubscriptionPlan(models.Model):
    _inherit = 'sale.subscription.plan'

    minimum_term_id = fields.Many2one(
        comodel_name='sale.subscription.minimum.term',
        string='Minimum Term',
        ondelete='restrict',
        readonly=False,
        store=True,
        index='btree_not_null',
        tracking=True
    )

    notice_term_id = fields.Many2one(
        comodel_name='sale.subscription.notice.term',
        string='Notice Term',
        ondelete='restrict',
        readonly=False,
        store=True,
        index='btree_not_null',
        tracking=True
    )

class SaleSubscriptionMinimumTerm(models.Model):
    _name = 'sale.subscription.minimum.term'
    _description = 'Subscription Minimum Terms'

    name = fields.Char(
        required=True,
        translate=True
    )

    active = fields.Boolean(
        default=True
    )

class SaleSubscriptionNoticeTerm(models.Model):
    _name = 'sale.subscription.notice.term'
    _description = 'Subscription Notice Terms'

    name = fields.Char(
        required=True,
        translate=True
    )

    active = fields.Boolean(
        default=True
    )
