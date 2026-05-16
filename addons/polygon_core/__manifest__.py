{
    'name': 'Polygon Core',
    'version': '1.0.0',
    'category': 'Hidden',
    'summary': 'Core module for Polygon Odoo 19 Architect',
    'description': 'Base customizations and architecture for the Polygon ERP system.',
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/polygon_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
