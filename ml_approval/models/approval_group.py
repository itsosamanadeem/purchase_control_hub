from odoo import models, fields, api #type: ignore


class ApprovalGroup(models.Model):
    _name = 'ml.approval.group'
    _description = 'Approval Group'
    _order = 'sequence, id'

    name = fields.Char(string='Group Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    level_ids = fields.One2many(
        'ml.approval.level',
        'group_id',
        string='Approval Levels'
    )
    description = fields.Text(string='Description')

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Group name must be unique!'),
    ]
    
    group_type_revenue_share = fields.Boolean(string='Revenue Share Group', default=False, help="Indicates if this group is for revenue share approvals.")
    group_type = fields.Selection([
        ('standard', 'Standard Group'),
        ('revenue_share', 'Revenue Share Group'),
        ('project', 'Project Group'),
        ('project_ceo_approval', 'Project CEO Approval Group'),
    ],string='Group Type', default='standard', required=True, help="Type of the approval group.")