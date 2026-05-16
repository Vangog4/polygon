{
    'name': 'Polygon CRM',
    'version': '1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Extended CRM logic for Polygon',
    'description': 'Custom lead types and estimated values for Polygon Odoo 19 Architect.',
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['crm', 'polygon_core'],
    'data': [
        'views/crm_lead_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
