{
    'name': 'Fastec - Community',
    'summary': 'Fastec - Community',
    'description': 'Fastec - Community',
    'author': 'FASTEC GmbH',
    'category': 'Custom',
    'version': '17.0.2.2.0',
    'license': 'LGPL-3',
    'depends': [
        'fastec_api_group',
        'documents',
        'hr',
    ],
    'data': [
        'views/portal.xml',
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/post_views.xml',
        'views/feed_views.xml',
        'views/community_menus.xml',
    ],
    'installable': True,
    'application': True,
}
