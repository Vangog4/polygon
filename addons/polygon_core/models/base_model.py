from odoo import models, fields

class PolygonBase(models.AbstractModel):
    _name = 'polygon.base'
    _description = 'Polygon Base Abstract Model'

    name = fields.Char(string='Name', required=True)
    active = fields.Boolean(default=True)
