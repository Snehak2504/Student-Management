{
    'name': 'Student Management',
    'version': '1.0',
    'summary': 'Manage students, courses and classes',
    'author': 'Sneha',
    'category': 'Education',
    'depends': ['base','mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/birthday_template.xml',
        'data/ir_cron_data.xml',        
        'views/ir_sequence.xml',
        'views/student_view.xml',
        'views/course_view.xml',
        'views/class_view.xml',
    ],
    'installable': True,
    'application': True,
}
