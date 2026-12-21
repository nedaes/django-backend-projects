# Django Backend Portfolio

A runnable collection adapted from Neda Esfandiari's project-oriented Backend Development with Django coursework at Quera College (certificate issued January 2025, Perfect level).

## What it demonstrates

| Module | Features |
| --- | --- |
| Blog API | Custom user model, registration, token authentication, logout, generic REST views, object-level authorization |
| Book finder | Django ORM, combined price range and case-insensitive name/author filters, query parameter validation |
| Inventory admin | Relational models, foreign keys, Django admin list filters, inline product editing, fieldsets and bulk deactivation |

The modules share a development configuration and local SQLite database. Portfolio preparation added project settings, migrations, input validation, permission enforcement, REST responses, regression tests and documentation. Original coursework datasets, credentials and assignment text are not included. This is an educational demonstration, not a production deployment.

## Run locally (Python 3.10+)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/admin/ to add sample books, categories, companies and products. Use fictitious data only. The local development configuration generates a random signing secret when no DJANGO_SECRET_KEY environment variable is provided. It is not intended for public deployment.

## API reference

| Method | Path | Access |
| --- | --- | --- |
| POST | /accounts/register/ | Public; username and password |
| POST | /accounts/login/ | Public; returns a token |
| POST | /accounts/logout/ | Token required; revokes the token |
| GET | /blog/posts/ | Token required |
| POST | /blog/posts/ | Token required; text field |
| GET | /blog/posts/{id}/ | Token required |
| DELETE | /blog/posts/{id}/ | Post author or staff |
| GET | /library/books/ | Public read-only |
| GET | /admin/ | Staff session |

Example book query: /library/books/?name=python&min_price=0&max_price=3000. The default bounds are 0 and 100000 in the stored integer price units; invalid numbers or inverted ranges return HTTP 400.

### API usage

Send JSON for registration and login, for example:

```json
{"username":"portfolio_demo","password":"<choose-a-strong-unique-password>"}
```

Use the returned token in the Authorization header for blog requests:

```
Authorization: Token <your-local-token>
Content-Type: application/json
```

Create a post using a JSON body such as {"text":"First portfolio post"}. The server assigns the authenticated author; clients cannot select another author.

## Automated tests

```bash
python manage.py test
```

Tests cover account creation, duplicate and weak credentials, login/logout, token revocation, blog author assignment, deletion permissions, book-filter combinations, invalid ranges and admin bulk actions. The test runner uses a separate database.

## Source and attribution

Based on Quera College coursework in Django models, ORM, requests, administration and Django REST Framework, with subsequent packaging and hardening for a standalone portfolio demonstration.
