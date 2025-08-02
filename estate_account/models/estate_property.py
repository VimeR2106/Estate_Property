from odoo import fields, models, api

class RealEstateAccount(models.Model):
    _inherit = "estate.property"

    def action_sold_property(self):
        account_move_obj = self.env["account.move"]
        for record in self:
            invoice_lines = [
                # 6% of the selling price
                (0, 0, {
                    "name": f"Commission for property {record.name}",
                    "quantity": 1,
                    "price_unit": record.selling_price * 0.06,
                }),
                # Administrative fees
                (0, 0, {
                    "name": f"Administrative fees for property {record.name}",
                    "quantity": 1,
                    "price_unit": 100.00,
                }),
            ]

            account_move_obj.create({
                "partner_id": record.partner_id.id,
                "move_type": "out_invoice",
                "invoice_line_ids": invoice_lines,
            })

        return super().action_sold_property()
