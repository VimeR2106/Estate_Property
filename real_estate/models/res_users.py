from odoo import fields, models, api

class ResUsers(models.Model):
    _inherit = "res.users"

    property_ids = fields.One2many(
        "estate.property", 
        "user_id", 
        compute="_compute_property_ids",
        store=False  # не сохраняем в базе
    )

    @api.depends()
    def _compute_property_ids(self):
        for user in self:
            user.property_ids = self.env["estate.property"].search([
                ("user_id", "=", user.id)
            ])
