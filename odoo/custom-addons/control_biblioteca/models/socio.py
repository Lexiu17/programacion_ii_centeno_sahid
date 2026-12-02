from odoo import fields, models


class Socio(models.Model):
    _name = 'biblioteca.socio'
    _description = 'Socio de biblioteca'
    _order = 'name'

    name = fields.Char(string='Nombre completo', required=True)
    documento = fields.Char(string='Documento')
    email = fields.Char(string='Correo electrónico')
    telefono = fields.Char(string='Teléfono')
    fecha_alta = fields.Date(
        string='Fecha de registro',
        default=fields.Date.context_today,
        required=True,
    )
    active = fields.Boolean(string='Activo', default=True)
    prestamo_ids = fields.One2many(
        'biblioteca.prestamo',
        'socio_id',
        string='Préstamos',
    )
