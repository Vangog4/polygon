{
    'name': 'Shmalyai Events & Field Ranges',
    'version': '1.0.0',
    'category': 'Marketing/Events',
    'summary': 'Management of mobile ranges, tactical events, and teambuilding',
    'description': """
        Organize and sell field range events using Shmalyai hardware.
        - Event templates for Corporate, Tactical, and Sporting events.
        - Integration with Project for logistics tracking.
        - Equipment reservation links.
    """,
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['event', 'project', 'shmalyai_core', 'shmalyai_fleet'],
    'data': [
        'data/event_product_data.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
