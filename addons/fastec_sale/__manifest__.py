{
    'name': 'Fastec - Sale',
    'summary': 'Fastec - Sale',
    'description': 'Fastec - Sale',
    'author': 'HAV Media GmbH',
    'category': 'Custom',
    'version': '17.0.1.5.0',
    'license': 'LGPL-3',
    'depends': [
        'sale_product_configurator',
        'sale_subscription',
        'hr',
    ],
    'data': [
        'views/hr_employee.xml',
        'views/product_template.xml',
        'views/sale_order.xml'
    ],
    'assets': {
        'web.assets_backend': [
            'fastec_sale/static/src/js/sale_product_field.js'
        ],
    },
}
