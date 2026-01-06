{
    'name': 'Cashflow Prediction',
    'version': '18.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Wizard untuk prediksi cashflow dengan durasi 1-6` bulan',
    'description': """
        Addon untuk membuat prediksi cashflow berdasarkan durasi yang dipilih user.
        User dapat memilih durasi prediksi dari 1 sampai 6 bulan.
        Dan menampilkan grafik hasil prediksi.
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': [
        'base',
        'account',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/cashflow_prediction_grafana_view.xml',
        'views/cashflow_prediction_wizard_view.xml',
        'views/menu_items.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
}