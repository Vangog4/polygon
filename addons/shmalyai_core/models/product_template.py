from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    shmalyai_device_type = fields.Selection([
        ('edge_node', 'Edge Node (ESP32 Target)'),
        ('central_hub', 'Central Hub (Raspberry Pi)'),
        ('accessory', 'Accessory / Spare Part'),
        ('software', 'Software / AI Feature'),
    ], string='Shmalyai Device Type', default='edge_node')

    shmalyai_hardware_rev = fields.Char(string='Hardware Revision')
    shmalyai_firmware_version = fields.Char(string='Current Firmware Version')
    
    # Target specific specs
    shmalyai_sensor_type = fields.Selection([
        ('vibration', 'Vibration'),
        ('acoustic', 'Acoustic'),
        ('optical', 'Optical (Camera)'),
        ('mixed', 'Mixed Sensors'),
    ], string='Sensor Type')

    shmalyai_is_kit = fields.Boolean(string='Is a Kit', help="Product is a bundle of multiple devices")
