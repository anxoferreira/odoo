from odoo import fields, models


class Viaje(models.Model):
    _name = 'viajes.viaje'
    _description = 'Viaje'
    _rec_name = 'titulo'

    titulo = fields.Char(required=True)
    fecha_inicio = fields.Date(default=fields.Date.context_today)
    duracion = fields.Integer(default=0, help='Duración en días enteros')
    plazas = fields.Integer(default=0, string='Capacidad de pasajeros')
    estado = fields.Selection([
        ('planeado', 'Planeado'), ('en_curso', 'En curso'),
        ('finalizado', 'Finalizado'),
    ], default='planeado', required=True)