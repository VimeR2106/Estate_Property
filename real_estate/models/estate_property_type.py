from odoo import fields, models, api

class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Property type"
    _order = 'sequence,name ASC'

    ##############
    #Model fields
    ##############

    name = fields.Char(required=True,)
    sequence = fields.Integer()

    ##############
    # Reletions with another model
    ##############

    property_ids = fields.One2many('estate.property','property_type_id',)
    offer_ids = fields.One2many('estate.property.offer','property_type_id',)

    ##############
    # Computed fields
    ##############  

    offer_count = fields.Integer(compute='_compute_offer_count',)


    ##############
    # SQL constraints
    ##############
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)',
        'The name must be unique')
    ]

    ##############
    # Compute methods
    ##############

    @api.depends('offer_ids')
    def _compute_offer_count(self):
        for record in self:
            record.offer_count = len(record.offer_ids)
    
    ##############
    # Actions
    ##############

    def action_view_offer(self):
        return {
            "name": "Offer",
            "type": "ir.actions.act_window",
            "view_mode": "list",
            "res_model":"estate.property.offer",
            "domain":[('id','in', self.offer_ids.ids)],
            "target": "new"
        }

