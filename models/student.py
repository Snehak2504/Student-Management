from odoo import models, fields, api, _
from odoo.exceptions import UserError
import re
from datetime import date

class Student(models.Model):
    _name = 'student.student'
    _description = 'Student'
    _rec_name = 'name'
    _order = 'id desc'

    name = fields.Char(string="Student Name", required=True)
    student_id = fields.Char(string='Sequence',copy=False,default="New",readonly=True, required=False)

    roll_number = fields.Char(string="Roll Number")
    admission_date = fields.Date(default=fields.Date.today)

    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ])
    
    date_of_birth = fields.Date()
    phone = fields.Char()
    email = fields.Char()
    address = fields.Text()

    father_name = fields.Char()
    mother_name = fields.Char()
    guardian_phone = fields.Char()

    course_id = fields.Many2one('student.course', string="Course")
    specializations_id = fields.Many2one('student.class', string="Specializations")
    interested_ids = fields.Many2many('student.class',string="Interested fields ")
     
    school_name = fields.Char()

    image = fields.Binary(string='Patient Image', max_width=1920, max_height=1920) 

    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('alumni', 'Alumni')
    ], default='draft')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:   
            if vals.get('student_id',_('New')) == _('New'):
                vals['student_id']=self.env['ir.sequence'].next_by_code('student.student') or _('New')
        return super(Student,self).create(vals_list)

 
    @api.constrains('email')
    def _check_email_format(self):
        email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
        for record in self:
            if record.email and not re.match(email_regex, record.email):
                raise UserError(_("Please enter a valid email address."))

    @api.constrains('phone')
    def _check_phone_number(self):
        for record in self:
            if record.phone:
                if not record.phone.isdigit() or len(record.phone) != 10:
                    raise UserError(_("Phone number must be exactly 10 digits."))


    def send_birthday_email(self):
        today = date.today()
        students = self.search([
            ('date_of_birth', '!=', False),
            ('email', '!=', False),
        ])
        template = self.env.ref(
            'student_management.student_birthday_email_template'
        )
        for student in students:
            if (
                student.date_of_birth.day == today.day and
                student.date_of_birth.month == today.month
            ):
                template.send_mail(student.id, force_send=True)


    @api.constrains('roll_number')
    def _check_unique_roll_number(self):
        for record in self:
            if record.roll_number:
                duplicate = self.search([
                    ('roll_number', '=', record.roll_number),
                    ('id', '!=', record.id)
                ], limit=1)
            if duplicate:
                raise UserError(_("Roll number must be unique!"))

