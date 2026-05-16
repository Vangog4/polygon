{
    'name': 'Shmalyai Website',
    'version': '1.0.0',
    'category': 'Website/Website',
    'summary': 'E-commerce and Landing for Shmalyai Smart Targets',
    'description': """
        Custom landing pages and e-commerce for Shmalyai.
        - AI features showcase.
        - Kit configurator.
    """,
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['website_sale', 'shmalyai_core'],
    'data': [
        'views/website_templates.xml',
        'views/website_templates_targets.xml',
        'views/website_templates_events.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
