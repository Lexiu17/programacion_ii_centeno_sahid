{
    'name': 'Equipos para préstamo',
    'summary': 'Gestiona equipos disponibles para préstamo y sus marcas.',
    'description': 'Registra equipos, categorías, estados y marcas.',
    'author': 'Nicolas Fernando Romero Giler',
    'category': 'Services',
    'version': '1.0.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/equipo_views.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
