from odoo import models, fields, api, _

class ShmalyaiDevice(models.Model):
    _name = 'shmalyai.device'
    _description = 'Shmalyai Hardware Device'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Device ID / Serial', required=True, tracking=True)
    product_id = fields.Many2one('product.product', string='Product Model', required=True)
    lot_id = fields.Many2one('stock.lot', string='Serial Number', help="Odoo Stock Serial Number")
    
    device_type = fields.Selection(related='product_id.shmalyai_device_type', store=True)
    
    partner_id = fields.Many2one('res.partner', string='Owner / Customer', tracking=True)
    status = fields.Selection([
        ('online', 'Online'),
        ('offline', 'Offline'),
        ('maintenance', 'Maintenance'),
        ('retired', 'Retired'),
    ], default='offline', tracking=True)

    last_ping = fields.Datetime(string='Last Connection')
    firmware_version = fields.Char(string='Installed Firmware')
    hardware_rev = fields.Char(related='product_id.shmalyai_hardware_rev', store=True)

    ip_address = fields.Char(string='Local IP')
    mac_address = fields.Char(string='MAC Address')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'lot_id' in vals and not vals.get('name'):
                lot = self.env['stock.lot'].browse(vals['lot_id'])
                vals['name'] = lot.name
        return super().create(vals_list)

class StockMove(models.Model):
    _inherit = 'stock.move'

    def _action_done(self, cancel_backorder=False):
        res = super(StockMove, self)._action_done(cancel_backorder=cancel_backorder)
        for move in self:
            # Check if it's a delivery to customer and product is a Shmalyai device
            if move.picking_code == 'outgoing' and move.product_id.shmalyai_device_type:
                for move_line in move.move_line_ids:
                    if move_line.lot_id:
                        # Auto-create device record in fleet
                        self.env['shmalyai.device'].sudo().create({
                            'product_id': move.product_id.id,
                            'lot_id': move_line.lot_id.id,
                            'partner_id': move.picking_id.partner_id.id,
                            'status': 'offline',
                        })
        return res
