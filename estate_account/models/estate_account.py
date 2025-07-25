from odoo import fields, models, api

class EstateAccount(models.Model):
    _name = "estate.account"
    _description = "Module of account"
    _inherit = ["account.account","estate.property"]

    tax_ids = fields.Many2many(
    'account.tax',
    'estate_account_tax_rel',   # уникальное имя таблицы
    'estate_account_id',        # имя поля, указывающего на эту модель
    'tax_id',                   # имя поля, указывающего на account.tax
    string='Estate Taxes',
    )
