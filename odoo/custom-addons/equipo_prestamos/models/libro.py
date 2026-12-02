from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Libro de biblioteca'
    _order = 'name'

    name = fields.Char(string='Título', required=True)
    autor = fields.Char(string='Autor', required=True)
    isbn = fields.Char(string='ISBN')
    categoria = fields.Char(string='Categoría')
    editorial = fields.Char(string='Editorial')
    anio_publicacion = fields.Integer(string='Año de publicación')
    ejemplares_totales = fields.Integer(
        string='Ejemplares totales',
        default=1,
        required=True,
    )
    ejemplares_disponibles = fields.Integer(
        string='Ejemplares disponibles',
        compute='_compute_ejemplares_disponibles',
        store=True,
    )

    @api.depends('ejemplares_totales')
    def _compute_ejemplares_disponibles(self):
        for libro in self:
            libro.ejemplares_disponibles = libro.ejemplares_totales

    @api.constrains('ejemplares_totales')
    def _check_ejemplares_totales(self):
        for libro in self:
            if libro.ejemplares_totales < 0:
                raise ValidationError('El total de ejemplares no puede ser negativo.')
