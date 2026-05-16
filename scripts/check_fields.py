
import odoo
from odoo import api, SUPERUSER_ID

def check_fields(env):
    Lead = env['crm.lead']
    fields = [f for f in Lead._fields if f.startswith('polygon_')]
    print(f'POLYGON_FIELDS: {fields}')

if __name__ == '__main__':
    # Odoo shell passes env automatically if run via odoo shell
    check_fields(env)
