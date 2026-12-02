from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo.marcas'
    _description = 'Marca de equipos'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de marca')
    descripcion = fields.Char(string='Descripción')
