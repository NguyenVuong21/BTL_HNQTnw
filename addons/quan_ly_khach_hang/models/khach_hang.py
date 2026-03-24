from odoo import models, fields, api

class KhachHang(models.Model):
    _name = 'khach_hang'
    # Kế thừa module mail để có tính năng chat & lịch sử
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Quản lý khách hàng'
    _rec_name = 'ten_khach_hang'

    # CÁC TRƯỜNG DỮ LIỆU 
    ten_khach_hang = fields.Char("Tên khách hàng", required=True, tracking=True)
    ma_so_thue = fields.Char("Mã số thuế")
    dia_chi = fields.Char("Địa chỉ")
    so_dien_thoai = fields.Char("Số điện thoại", tracking=True)
    email = fields.Char("Email", tracking=True)
    
    # Mã tự động
    ma_khach_hang = fields.Char("Mã khách hàng", required=True, copy=False, readonly=True, default='Mới')

    # Liên kết module Nhân sự
    nhan_vien_id = fields.Many2one('nhan_vien', string="Nhân viên phụ trách", tracking=True)
    
    # Liên kết bảng Văn bản
    van_ban_ids = fields.One2many('van_ban', 'khach_hang_id', string="Hồ sơ tài liệu")

    # HÀM TẠO MÃ TỰ ĐỘNG 
    @api.model
    def create(self, vals):
        if vals.get('ma_khach_hang', 'Mới') == 'Mới':
            vals['ma_khach_hang'] = self.env['ir.sequence'].next_by_code('khach.hang') or 'Mới'
        return super(KhachHang, self).create(vals)
    #           PHẦN TỰ ĐỘNG HÓA QUY TRÌNH (MỨC 2)
   
    # 1. HÀM PHỤ TRỢ (HELPER FUNCTION)
    def _tao_van_ban_tu_dong(self, loai_giay_to, ten_goi_nho):
        for rec in self:
            self.env['van_ban'].create({
                'ten_tai_lieu': ten_goi_nho + ' - ' + rec.ten_khach_hang, 
                'loai_tai_lieu': loai_giay_to,     
                'khach_hang_id': rec.id,          
                'state': 'nhap'                    
            })
            rec.message_post(body=f" Hệ thống đã tự động tạo: {ten_goi_nho}")

    #  CÁC NÚT BẤM CHỨC NĂNG
    
    def action_tao_hop_dong(self):
        self._tao_van_ban_tu_dong('hop_dong', 'Hợp đồng dịch vụ')

    def action_tao_bao_gia(self):
        self._tao_van_ban_tu_dong('bao_gia', 'Bảng báo giá')
        
    def action_tao_phap_ly(self):
        self._tao_van_ban_tu_dong('phap_ly', 'Cam kết bảo mật (NDA)')

    def action_tao_toan_bo_ho_so(self):
        self.action_tao_hop_dong()
        self.action_tao_bao_gia()
        self.action_tao_phap_ly()