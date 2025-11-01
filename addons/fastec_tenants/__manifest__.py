{
    'name': 'Fastec - Tenants',
    'summary': 'Fastec - Tenants',
    'description': 'Fastec - Tenants',
    'author': 'FASTEC GmbH & HAV Media GmbH',
    'category': 'Custom',
    'version': '17.0.1.2.0',
    'license': 'LGPL-3',
    'depends': [
        'fastec_sale_history',
        'sale_subscription',
        'fastec_api_group',
    ],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/res_partner.xml',
        'views/tenants_views.xml',
        'views/sale_order_views.xml',
        'views/tenants_menus.xml',
    ],
    'installable': True,
    'application': True,
}
