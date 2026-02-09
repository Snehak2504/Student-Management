from odoo import models, fields

class StudentClass(models.Model):
    _name = 'student.class'
    _description = 'Student Class'

    name = fields.Char(required=True)
    course_id = fields.Many2one('student.course')
    teacher_name = fields.Char()
    start_date = fields.Date()
    end_date = fields.Date()

    