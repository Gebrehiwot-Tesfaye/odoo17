{
    'name': 'Fastec - Remote Access Logs',
    'summary': 'Fastec - Remote Access Logs',
    'description': 'Fastec - Remote Access Logs',
    'author': 'FASTEC GmbH',
    'category': 'Custom',
    'version': '17.0.1.0.1',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'helpdesk',
        'fastec_systems',
        'fastec_tenants',
        'fastec_tickets',
    ],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/fastec_remote_access_log_views.xml',
        'views/helpdesk_ticket.xml',
        'views/fastec_remote_access_log_wizard.xml',
        'views/fastec_systems_views.xml',
    ],
}
