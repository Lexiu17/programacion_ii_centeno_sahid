{
    'name': 'Control de biblioteca',
    'summary': 'Administra libros, socios y préstamos.',
    'description': 'Catálogo de libros y control básico de préstamos y devoluciones.',
    'category': 'Services',
    'version': '1.0.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/biblioteca_views.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
