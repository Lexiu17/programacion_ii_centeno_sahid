from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class Prestamo(models.Model):
    _name = 'biblioteca.prestamo'
    _description = 'Préstamo de biblioteca'
    _order = 'fecha_prestamo desc, id desc'

    name = fields.Char(string='Préstamo', compute='_compute_name', store=True)
    libro_id = fields.Many2one(
        'biblioteca.libro',
        string='Libro',
        required=True,
        ondelete='restrict',
    )
    socio_id = fields.Many2one(
        'biblioteca.socio',
        string='Socio',
        required=True,
        ondelete='restrict',
    )
    fecha_prestamo = fields.Date(
        string='Fecha de préstamo',
        default=fields.Date.context_today,
        required=True,
    )
    fecha_limite = fields.Date(
        string='Fecha límite de devolución',
        default=lambda self: fields.Date.add(fields.Date.context_today(self), days=14),
        required=True,
    )
    fecha_devolucion = fields.Date(string='Fecha de devolución', readonly=True)
    estado = fields.Selection(
        [
            ('prestado', 'Prestado'),
            ('devuelto', 'Devuelto'),
        ],
        string='Estado',
        default='prestado',
        required=True,
        readonly=True,
    )

    @api.depends('libro_id.name', 'socio_id.name', 'fecha_prestamo')
    def _compute_name(self):
        for prestamo in self:
            fecha = (
                fields.Date.to_string(prestamo.fecha_prestamo)
                if prestamo.fecha_prestamo
                else ''
            )
            prestamo.name = ' - '.join(
                parte
                for parte in (
                    prestamo.libro_id.name,
                    prestamo.socio_id.name,
                    fecha,
                )
                if parte
            )

    @api.constrains('libro_id', 'estado')
    def _check_disponibilidad_libro(self):
        for prestamo in self.filtered(lambda registro: registro.estado == 'prestado'):
            if not prestamo.libro_id:
                continue
            activos = prestamo.libro_id.prestamo_ids.filtered(
                lambda registro: registro.estado == 'prestado'
            )
            if len(activos) > prestamo.libro_id.ejemplares_totales:
                raise ValidationError('No hay ejemplares disponibles para este préstamo.')

    @api.constrains('fecha_prestamo', 'fecha_limite', 'fecha_devolucion')
    def _check_fechas(self):
        for prestamo in self:
            if prestamo.fecha_limite < prestamo.fecha_prestamo:
                raise ValidationError(
                    'La fecha límite no puede ser anterior a la fecha del préstamo.'
                )
            if prestamo.fecha_devolucion and prestamo.fecha_devolucion < prestamo.fecha_prestamo:
                raise ValidationError(
                    'La fecha de devolución no puede ser anterior a la fecha del préstamo.'
                )

    def action_marcar_devuelto(self):
        for prestamo in self:
            if prestamo.estado != 'prestado':
                raise UserError('Este préstamo ya fue devuelto.')
            prestamo.write({
                'estado': 'devuelto',
                'fecha_devolucion': fields.Date.context_today(prestamo),
            })
