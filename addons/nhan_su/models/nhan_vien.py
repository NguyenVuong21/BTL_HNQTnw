from odoo import models, fields, api

class NhanVien(models.Model):
    _name = 'nhan_vien'
    _description = 'Bảng chứa thông tin nhân viên'
    _rec_name = 'ten_nhan_vien'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    _sql_constraints = [
        ('ma_dinh_danh_unique', 'unique(ma_dinh_danh)', 'Mã nhân viên này đã tồn tại!')
    ]

    ma_dinh_danh = fields.Char("Mã định danh", required=True)
    ten_nhan_vien = fields.Char("Họ và tên", required=True)
    anh_dai_dien = fields.Image("Ảnh đại diện", max_width=1920, max_height=1920)
    ngay_sinh = fields.Date("Ngày sinh")
    que_quan = fields.Char("Quê quán")
    email = fields.Char("Email")
    so_dien_thoai = fields.Char("Số điện thoại")

    phong_ban = fields.Selection([
        ('kd', 'Kinh doanh'),
        ('kt', 'Kế toán'),
        ('it', 'Công nghệ thông tin'),
        ('ns', 'Nhân sự'),
        ('kho', 'Kho vận')
    ], string="Phòng ban", default='ns')

    chuc_vu = fields.Selection([
        ('nv', 'Nhân viên'),
        ('tp', 'Trưởng phòng'),
        ('gd', 'Giám đốc')
    ], string="Chức vụ", default='nv')

    van_ban_count = fields.Integer(
        "Số văn bản", 
        compute='_compute_van_ban_count'
    )

    def _compute_van_ban_count(self):
        for rec in self:
            rec.van_ban_count = self.env['van_ban'].search_count([
                ('nhan_vien_xu_ly_id', '=', rec.id)
            ])

    def action_xem_van_ban(self):
        return {
            'name': 'Văn bản phụ trách',
            'type': 'ir.actions.act_window',
            'res_model': 'van_ban',
            'view_mode': 'tree,form',
            'domain': [('nhan_vien_xu_ly_id', '=', self.id)],
        }