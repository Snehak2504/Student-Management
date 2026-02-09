from odoo import models, fields, api

class StudentCourse(models.Model):
    _name = 'student.course'
    _description = 'Student Course'

    name = fields.Char(required=True)
    course_code = fields.Char()
    duration = fields.Char()
    fees = fields.Float()
    description = fields.Text()
    course_ids = fields.One2many('student.student','course_id',string='Area of Interest',required=True)
    course_count = fields.Integer(string="course count",compute='_compute_course_count')

    @api.depends('course_ids')
    def _compute_course_count(self):
        for record in self:
            record.course_count = len(record.course_ids)

    def action_open_courses(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Courses',
            'res_model': 'student.student',
            'view_mode': 'list,form',
            'domain' : [('course_id','=',self.id)],
            'context': {
                'default_course_id': self.id
            }
        }
