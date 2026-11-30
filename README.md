# BiblioNumérique – Digital Library Manager

![CI](https://github.com/SidAhmed200/biblionumerique/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5-green)

A Django web application to manage a library: **authors, books and loans**. It offers both a server-rendered
web UI and a REST API.

## Features

- **Web UI** (Django templates): full CRUD for authors, books (class-based views) and loans; return a book;
  list the books of an author; list the loans of a reader
- **REST API** (Django REST Framework): `/api/auteurs/`, `/api/livres/`, `/api/emprunts/`
- **Authentication and authorization**: login and logout; create, update and delete actions are protected by
  Django **permissions** (`add_auteur`, `change_livre`…), so readers can browse while librarians manage the catalogue
- **Sessions**: visit counter on the home page
- Unique ISBN constraint, tracking of available books

## Data model

```
Auteur 1 ──── * Livre 1 ──── * Emprunt
(nom, prénom,    (titre, isbn,   (nom_lecteur, date_emprunt,
 nationalité)     pages, dispo)   date_retour)
```

## Run locally

```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Web UI: http://127.0.0.1:8000/gestion/livres/
- API: http://127.0.0.1:8000/api/
- Admin: http://127.0.0.1:8000/admin/

In production, set the `SECRET_KEY` and `DEBUG=False` environment variables.

## Tests

```bash
python manage.py test
```

The tests cover the API, the ISBN constraint, login and permission rules, the session counter, and the
"books by author" and "loans by reader" pages.

## Context

Academic project (advanced web programming, Django), built by Sid Ahmed Mekiri.
