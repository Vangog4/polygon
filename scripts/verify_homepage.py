
import odoo
from odoo.tools import config
config.parse_config(['--config', '/etc/odoo/odoo.conf'])
db_name = 'polygon_prod'
from odoo.modules.registry import Registry
registry = Registry(db_name)
with registry.cursor() as cr:
    env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
    page = env['website.page'].search([('url', '=', '/')], limit=1)
    if page:
        print(f'PAGE_FOUND: {page.name} (Key: {page.key})')
        # Check if it has our content
        if 'ШМАЛЯЙ' in page.arch:
            print('CONTENT_VERIFIED: True')
        else:
            print('CONTENT_VERIFIED: False')
    else:
        print('PAGE_NOT_FOUND')
