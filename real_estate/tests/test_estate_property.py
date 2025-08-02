from odoo.exceptions import UserError
from .common import TestRealEstateCommon

class TestRealEstate(TestRealEstateCommon):

    def test_prevent_deleting_active(self):
        '''
        Test error if you delete active record
        '''
        self.property_1.state = 'received'

        with self.assertRaises(UserError) as error:
            self.property_1.unlink()
        # Проверим текст ошибки
        self.assertIn("Can't delete active record", str(error.exception), "Error message must be: Can't delete active record")

    def test_compute_best_price(self):
        self.property_1.write({
            "offer_ids": [
                (0, 0, {
                    "price": 500,
                    "partner_id": self.env.ref("base.res_partner_3").id,
                })
            ]
        })
        self.assertEqual(500, self.property_1.best_price,f"Price is {int(self.property_1.best_price)}. Best price must be 500")

    def test_action_cancel_property(self):
        self.property_1.state = 'sold'
        with self.assertRaises(UserError) as  error:
            self.property_1.action_cancel_property()
        self.assertIn("Sold property can not be canceled.", str(error.exception), "Sold property can not be canceled.")

    def test_action_sold_property(self):
        self.property_1.state = 'received'
        with self.assertRaises(UserError) as error:
            self.property_1.action_sold_property()
        self.assertIn("You can't sell property with no offers accepted.",str(error.exception),"You can't sell property with no offers accepted.")