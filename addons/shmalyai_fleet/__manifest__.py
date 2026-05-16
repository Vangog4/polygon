{
    'name': 'Shmalyai IoT Fleet',
    'version': '1.0.0',
    'category': 'Operations/Fleet',
    'summary': 'IoT fleet management for Shmalyai Hubs and Targets',
    'description': """
        Tracks deployed hardware (Raspberry Pi Hubs and ESP32 Targets).
        Monitors device status, location, and firmware versions.
    """,
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['fleet', 'shmalyai_core', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/shmalyai_device_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
