# ObraLog

A small personal Django application to track home-construction expenses:
categories, paid/pending expenses, a dashboard with totals by category,
and CSV export.

## Features

- Login/logout with `django.contrib.auth` (all pages require login)
- CRUD for expense categories and expenses
- Dashboard: total paid, total pending, totals grouped by category
- CSV export of expenses
- Sample-data seed command with fictitious data
- Automated tests for expense creation, dashboard totals and CSV export

## Tech stack

- Python + Django
- SQLite
- Django templates (no frontend framework)

## How to run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed            # optional fictitious sample data
python manage.py runserver
```

Then open http://127.0.0.1:8000/ and log in.

## How to run tests

```bash
python manage.py test
```

## Project structure

- `config/` — Django project settings and root URLs
- `expenses/` — models, forms, views, templates, tests and seed command
