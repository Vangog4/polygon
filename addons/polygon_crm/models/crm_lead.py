from odoo import models, fields

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    polygon_lead_type = fields.Selection([
        ('technical', 'Technical'),
        ('commercial', 'Commercial'),
        ('strategic', 'Strategic'),
    ], string='Polygon Lead Type', default='commercial')

    polygon_estimated_value = fields.Monetary(
        string='Polygon Estimated Value',
        currency_field='company_currency'
    )

    shmalyai_interest_ids = fields.Many2many(
        'product.template',
        string='Interested Kits',
        domain=[('shmalyai_is_kit', '=', True)]
    )
