{
    'name': 'Fastec - Portal',
    'summary': 'Fastec - Portal',
    'description': 'Fastec - Portal',
    'author': 'FASTEC GmbH & HAV Media GmbH',
    'category': 'Custom',
    'version': '17.0.1.4.0',
    'license': 'LGPL-3',
    'depends': [
        'mail',
        'fastec_contact',
        'web',
        'fastec_community',
    ],
    'data': [
        'views/templates.xml',
        'views/portal_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'fastec_portal/static/src/scss/portal_styles.scss',
        ],
    },
}
