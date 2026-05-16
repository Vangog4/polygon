{
    'name': 'Shmalyai MRP',
    'version': '1.0.0',
    'category': 'Manufacturing/Manufacturing',
    'summary': 'Manufacturing and BoMs for Shmalyai Kits',
    'description': """
        Handles assembly of Shmalyai kits (Старт, Движ, Штурм, Нейро).
        Pre-configured specifications for smart targets.
    """,
    'author': 'Gemini CLI Odoo Architect',
    'depends': ['mrp', 'shmalyai_core'],
    'data': [
        'data/kit_data.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
