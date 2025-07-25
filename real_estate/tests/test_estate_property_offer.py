from odoo.exceptions import ValidationError
from .common import TestRealEstateCommon

class TestRealEstateOffer(TestRealEstateCommon):

    
    def test_check_price_1(self):
        '''
        Test constrains if you create offer cheaper than expected price
        '''

        with self.assertRaises(ValidationError) as error:
            self.offer_1.price = 50
        self.assertIn("The selling price must be at least 90%' 'of the expected price!"
                    "You must reduce the expected price if you want to accept this offer."
                    ,str(error.exception), "Error message must be: The selling price must be at least 90%' 'of the expected price!"
                    "You must reduce the expected price if you want to accept this offer.")
    
    def test_check_price_2(self):
        '''
        Test constrains if you create offer cheaper then best price another offer
        '''
        with self.assertRaises(ValidationError) as error:
            self.offer_2.price=120
        self.assertIn("You can't create an offer with a lower amount than an existing offer." ,str(error.exception), 
        "You can't create an offer with a lower amount than an existing offer.")