from odoo.tests.common import TransactionCase

class TestRealEstateCommon(TransactionCase):
    @classmethod

    def setUpClass(cls):
        super().setUpClass()

        cls.property_type = cls.env['estate.property.type'].create(
            {
                'name':'Castle'
            }
        )


        # Estate Property
        cls.property = cls.env['estate.property']
        #Create record
        cls.property_1 = cls.property.create(
            {
                "description":"Good",
                "postcode":"2007",
                "expected_price": 100,
                "living_area":10,
                "garage":True,
                "garden":True,
                "property_type_id": cls.property_type.id
            }
        )
        #Estate Property Offer
        cls.property_offer = cls.env['estate.property.offer']
        # Create offer
        cls.offer_1 = cls.property_offer.create(
            {
                "price": 150,
                "partner_id": cls.env.ref("base.res_partner_1").id,
                "property_id": cls.property_1.id
            }
        )
        cls.offer_2 = cls.property_offer.create(
            {
                "price": 200,
                "partner_id": cls.env.ref("base.res_partner_2").id,
                "property_id": cls.property_1.id
            }
        )