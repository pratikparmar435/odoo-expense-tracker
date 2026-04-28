from odoo import models,fields

class Expense(models.Model):
    _name = 'expense.tracker'
    _description = 'Expense Tracker'

    name = fields.Char(string='Expense Name')
    amount = fields.Integer(default=0)
    spend_date = fields.Date(default=fields.Date.today)