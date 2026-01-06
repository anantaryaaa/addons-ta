# -*- coding: utf-8 -*-

from odoo import api, fields, models
from odoo.exceptions import UserError
import requests
import base64

class CashflowPredictionWizard(models.TransientModel):
    show_grafana = fields.Boolean('Show Grafana', default=False)
    def action_show_grafana(self):
        self.ensure_one()
        self.show_grafana = True
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'cashflow.prediction.wizard',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'context': self.env.context,
        }
    _name = 'cashflow.prediction.wizard'
    _description = 'Cashflow Prediction Wizard'

    dataset_file = fields.Binary('Upload Dataset (CSV/XLSX)', required=True)
    dataset_filename = fields.Char('Dataset Filename')
    n_forecast = fields.Selection(
        [(str(i), f'{i} Bulan') for i in range(1, 13)],
        string='Jumlah Bulan Prediksi',
        required=True,
        default='1'
    )
    status_message = fields.Text('Status', readonly=True)

    def action_run_prediction(self):
        self.ensure_one()
        # Validasi file upload dan filename
        if not self.dataset_file:
            self.status_message = 'Silakan upload file dataset (CSV/XLSX) terlebih dahulu.'
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'cashflow.prediction.wizard',
                'view_mode': 'form',
                'res_id': self.id,
                'target': 'new',
                'context': self.env.context,
            }
        filename = self.dataset_filename or 'dataset.csv'
        url = "http://localhost:8000/run-prediksi/"
        try:
            file_content = base64.b64decode(self.dataset_file)
            files = {'file': (filename, file_content)}
            data = {'n_forecast': self.n_forecast}
            response = requests.post(url, files=files, data=data, timeout=120)
            response.raise_for_status()
            try:
                result = response.json()
                if result:
                    msg = result.get('message', 'Prediksi berhasil dijalankan.')
                else:
                    msg = 'Prediksi berhasil, tidak ada pesan dari server.'
            except Exception:
                msg = f'Prediksi berhasil, tapi tidak ada response JSON dari server. Status: {response.status_code}'
            self.status_message = msg
        except Exception as e:
            self.status_message = f'Error: {str(e)}'
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'cashflow.prediction.wizard',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'context': self.env.context,
        }