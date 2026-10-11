# Django Blog Website (project_two)

A content-managed blog built with **Django**. Visitors can browse published posts, read articles, view About and Contact pages, and submit comments. Site content and blog posts are managed through Django Admin.

## Features

- Home page showing published blog posts, ordered by publication date.
- Individual post pages with date- and slug-based URLs.
- Draft and published post statuses, author attribution, and post images.
- Comments submitted by visitors; only active (approved) comments appear under posts.
- Editable Home, About, and Contact page content.
- Image validation for page header images (minimum 1000 × 500 pixels).
- Django Admin for managing content.

## Tech stack

- Python and **Django 5.2**
- SQLite (development database)
- Django templates, HTML/CSS
- Pillow for image handling and validation

## Run locally

This repository does not currently include a `requirements.txt`. Install the packages used by the application manually:

```bash
git clone https://github.com/mohamed1641/project_two.git
cd project_two
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install Django and Pillow, set up the database, and start the development server:

```bash
pip install "Django>=5.2,<5.3" Pillow
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open **http://127.0.0.1:8000/** and manage content at **http://127.0.0.1:8000/admin/**.

**Initial content:** Before visiting the public pages, create at least one Home, About, and Contact page record in Django Admin. The current views expect these records to exist. Create posts and set their status to **Published** to display them on the home page.

## Main routes

| Route | Purpose |
| --- | --- |
| `/` | Published posts |
| `/about/` | About page |
| `/contact/` | Contact page |
| `/post/<year>/<month>/<day>/<slug>/` | Post details and approved comments |
| `/admin/` | Django administration |

## Project structure

```text
project_two/
├── blog/               # Models, forms, views, URLs, and templates
├── project_two/        # Django settings and project URLs
├── images/             # Sample image assets
└── manage.py
```

## Development and deployment notes

This is a **development project**, not a production-ready deployment. The current settings contain a hard-coded Django secret key and `DEBUG=True`. **Rotate the exposed secret key**, move secrets to environment variables, configure `ALLOWED_HOSTS`, and run Django deployment checks before hosting publicly. Some static assets may need to be restored/configured for production.

## Repository

[Source code on GitHub](https://github.com/mohamed1641/project_two)
