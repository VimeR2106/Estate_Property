from datetime import date, datetime
from dateutil.relativedelta import relativedelta
from odoo import fields, models, api, _
from odoo.exceptions import ValidationError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Offers for property"
    _order = 'price DESC'

    ##############
    #Computed fields
    ##############

    name = fields.Char(compute='_compute_name',)

    ##############
    #Model fields
    ##############

    price = fields.Float()
    status = fields.Selection(
        selection=[('accepted','Accepted'),('refused','Refused')],
        copy=False,
    )
    validity = fields.Integer(default = 7,)
    date_deadline = fields.Date(compute="_compute_date_deadline",)

    ##############
    # Reletions with another model
    ##############

    partner_id = fields.Many2one("res.partner", required=True,)
    property_id = fields.Many2one("estate.property", required=True,  ondelete='cascade',)
    property_type_id = fields.Many2one(related='property_id.property_type_id', store='True',)
    
    ##############
    # SQL constraints
    ##############
    
    _sql_constraints = [
        ('check_positive', 'CHECK(price > 0)',
        'The price must be strictly positive')
    ]

    ##############
    # Compute methods
    ##############

    @api.depends("partner_id", "property_id")
    def _compute_name(self):
        for record in self:
            partner_name = record.partner_id.display_name or ""
            property_name = record.property_id.display_name or ""
            record.name = f"{partner_name} - {property_name}"

    @api.depends("validity")
    def _compute_date_deadline(self):
        for record in self:
            if not record.create_date:
                record.create_date = datetime.now()
            record.date_deadline = record.create_date + relativedelta(days = record.validity)
         
    ##############
    # Constraints
    ##############
    
    @api.constrains('price')
    def _check_price(self):
        if self.env.context.get('skip_offer_check'):
            return  # Отключаем проверку при загрузке демо-данных

        for record in self:
            if record.price < record.property_id.expected_price * 0.9:
                raise ValidationError(_(
                    "The selling price must be at least 90%% of the expected price! "
                    "You must reduce the expected price if you want to accept this offer."
                ))
            if record.price < record.property_id.best_price:
                raise ValidationError(_(
                    "You can't create an offer with a lower amount than an existing offer."
                ))


    ##############
    # CRUD Methods
    ##############

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            property_id = vals.get("property_id")

            #Get recordset from cach based on  record id

            property = self.env["estate.property"].browse(property_id)
            if not property.offer_ids:
                property.update(
                    {
                        'state':'received'
                    }
                )
                break
        return super().create(vals_list)

        # Do some business logic, modify vals...
        ...
        # Then call super to execute the parent method

        
        # Modify create method result 
        

        # result = super().create(vals)
        # for record in result:
        #     property = record.property_id
        #     if len(property.offer_ids) == 1 and property.state=='new':
        #         property.update(
        #             {
        #                 'state':'received'
        #             }
        #         )
        #         return result

    ##############
    # Actions
    ##############

    def action_accept_property(self):
        """
        Accecpt button change record state to accepted
        other records change state to refuse
        """
        
        for record in self:
            record.update(
                {
                    "status":'accepted',
                }
            )
            record.property_id.write(
                {
                    "partner_id": record.partner_id,
                    "selling_price": record.price,
                    "state": "accepted"
                }
            )
            offer = record.property_id.offer_ids
            offer -= record
            offer.write(
                {
                    "status":'refused'
                }
            )

    def action_refuse_property(self):
        """
        change record state refuse
        """
        for record in self:
            record.update(
                {
                    "status":'refused'
                }
            )

