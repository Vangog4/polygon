{
    'name': 'Shmalyai Sales',
    'version': '1.0.0',
    'category': 'Sales/Sales',
    'summary': 'Custom pricing and sales logic for Shmalyai',
    'description': """
        Handles B2B/B2C/B2G pricing tiers for Shmalyai ecosystem.
        Integrates with hardware kits.
    """,
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['sale_management', 'shmalyai_core'],
    'data': [
        'data/pricelist_data.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
