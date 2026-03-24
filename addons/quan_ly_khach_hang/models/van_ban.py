from odoo import models, fields, api
from datetime import date

class VanBan(models.Model):
    _name = 'van_ban'
    _description = 'Quản lý văn bản, tài liệu'

    # Gợi ý 2: Mã tự động - field name thành readonly
    name = fields.Char("Mã văn bản", required=True, copy=False, readonly=True, default='Mới')

    loai_tai_lieu = fields.Selection([
        ('hop_dong', 'Hợp đồng'),
        ('bao_gia', 'Báo giá'),
        ('phap_ly', 'Tài liệu pháp lý'),
        ('khac', 'Khác')
    ], string="Loại tài liệu", default='khac')

    ten_tai_lieu = fields.Char("Tên tài liệu") 

    file_dinh_kem = fields.Binary("File đính kèm")
    ten_file = fields.Char("Tên file")

    khach_hang_id = fields.Many2one('khach_hang', string="Thuộc khách hàng")
    partner_id = fields.Many2one('res.partner', string="Khách hàng (Đối tác)")
    nhan_vien_xu_ly_id = fields.Many2one('nhan_vien', string="Nhân viên xử lý")

    ngay_het_han = fields.Date("Ngày hết hạn")
    
    tinh_trang_han = fields.Selection([
        ('con_han', 'Còn hạn'),
        ('sap_het_han', 'Sắp hết hạn'),
        ('het_han', 'Hết hạn'),
    ], string="Tình trạng hạn", compute='_compute_tinh_trang_han', store=True)

    state = fields.Selection([
        ('nhap', 'Nháp'),
        ('hieu_luc', 'Đang hiệu lực'),
        ('huy', 'Đã hủy')
    ], string="Trạng thái", default='nhap')

    @api.depends('ngay_het_han')
    def _compute_tinh_trang_han(self):
        today = date.today()
        for rec in self:
            if not rec.ngay_het_han:
                rec.tinh_trang_han = 'con_han'
            else:
                delta = (rec.ngay_het_han - today).days
                if delta < 0:
                    rec.tinh_trang_han = 'het_han'
                elif delta < 30:
                    rec.tinh_trang_han = 'sap_het_han'
                else:
                    rec.tinh_trang_han = 'con_han'

    @api.model
    def create(self, vals):
        if vals.get('name', 'Mới') == 'Mới':
            today = date.today()
            seq = self.env['ir.sequence'].next_by_code('van.ban') or '000'
            vals['name'] = f"{today.year}/{today.month:02d}/{seq}"
        return super(VanBan, self).create(vals)

    def action_duyet(self):
        for rec in self:
            rec.state = 'hieu_luc'

    def action_huy(self):
        for rec in self:
            rec.state = 'huy'