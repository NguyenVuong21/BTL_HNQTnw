{
    'name': 'Quản lý Khách hàng & Văn bản',
    'version': '1.0',
    'summary': 'Module mở rộng tích hợp với Nhân sự',
    
    'depends': ['base', 'nhan_su', 'mail'],


    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/van_ban_view.xml',
        'views/khach_hang_view.xml',
    ],
    'application': True,
}