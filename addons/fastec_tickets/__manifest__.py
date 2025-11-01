{
    'name': 'Fastec - Tickets',
    'summary': 'Fastec - Tickets',
    'description': 'Fastec - Tickets',
    'author': 'FASTEC GmbH',
    'category': 'Custom',
    'version': '17.0.1.0.2',
    'license': 'LGPL-3',
    'depends': [
        'portal',
        'helpdesk',
        'fastec_tenants',
        'fastec_systems',
    ],
    'data': [
        'views/portal.xml',
        'views/helpdesk_ticket.xml',
        'security/helpdesk_ticket_rules.xml',
    ],
}
