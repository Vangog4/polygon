{
    'name': 'Shmalyai Core',
    'version': '1.0.0',
    'category': 'Operations/IoT',
    'summary': 'Core product and hardware definitions for Shmalyai Smart Targets',
    'description': """
        Base module for Shmalyai ERP.
        - Defines Hardware Node types (Edge vs Hub).
        - Extended product specifications for smart targets.
        - Firmware version tracking.
    """,
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['product', 'polygon_core', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'data/product_data.xml',
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
