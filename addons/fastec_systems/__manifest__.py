{
    'name': 'Fastec - Systems',
    'summary': 'Fastec - Systems',
    'description': 'Fastec - Systems',
    'author': 'FASTEC GmbH',
    'category': 'Custom',
    'version': '17.0.1.3.0',
    'license': 'LGPL-3',
    'depends': [
        'contacts',
        'helpdesk',
        'fastec_api_group',
    ],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/res_partner.xml',
        'views/systems_views.xml',
        'views/systems_menus.xml',
        'views/helpdesk_ticket.xml'
    ],
    'installable': True,
    'application': True,
}
