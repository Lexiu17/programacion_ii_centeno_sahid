{
    'name': 'Equipos y biblioteca',
    'summary': 'Gestiona equipos y libros.',
    'description': 'Registra equipos y administra el catálogo de libros.',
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
