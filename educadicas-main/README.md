# Educadicas

Revista científica digital construída com Python (Flask), Tailwind CSS e JavaScript.

## Executar localmente

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abra `http://127.0.0.1:5000`.

## Produção

```bash
gunicorn app:app
```
