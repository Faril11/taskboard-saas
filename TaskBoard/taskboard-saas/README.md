# TaskBoard (SaaS demo) - Tugas-13 CAK3EAB3

Aplikasi to-do berbasis Flask yang menerapkan 3 prinsip Twelve-Factor App.

| Faktor | Penerapan |
|---|---|
| I. Codebase | Satu codebase di satu repo Git, banyak deploy (dev/staging/prod) |
| II. Dependencies | Dideklarasikan eksplisit & dipin di `requirements.txt`, diisolasi dengan `venv` |
| III. Config | Semua konfigurasi dari environment variable (`.env` untuk dev, `.env.example` sebagai templat) |

## Menjalankan
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

## Endpoint
- `GET /` , `GET /health`
- `GET /tasks`, `POST /tasks` (`{"title": "..."}`), `PATCH /tasks/<id>`, `DELETE /tasks/<id>`

## Production
`gunicorn -b 0.0.0.0:$PORT app.main:app`
