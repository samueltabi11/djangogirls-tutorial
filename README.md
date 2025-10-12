# Samuel's Django Blog

A simple blog application built with Django as part of the Django Girls tutorial.

## Features
- Create and publish blog posts
- Admin interface for managing posts
- Clean, responsive design
- Deployed on PythonAnywhere

## Technologies Used
- Python 3
- Django 4.2
- SQLite Database
- HTML/CSS

## Local Setup

1. Clone the repository
2. Create virtual environment: `python3 -m venv myvenv`
3. Activate: `source myvenv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python3 manage.py migrate`
6. Create superuser: `python3 manage.py createsuperuser`
7. Run server: `python3 manage.py runserver`

## Admin Credentials (for tutorial purposes)
Username: Samuel
password: 12345Ogar
## Live Demo
[Will add PythonAnywhere URL here]
# Django Blog - Templates & CSS Assignment

Enhanced Django blog with custom CSS styling and advanced template features.

## Assignment Sections Completed

### ✅ Dynamic Data in Templates
- Passed dynamic variables from views to templates
- Added post count and current year
- Implemented reading time calculation

### ✅ Django Templates
- Used template variables: `{{ variable }}`
- Used template tags: `{% for %}`, `{% if %}`, `{% url %}`
- Used template filters: `|date`, `|truncatewords`, `|linebreaksbr`
- Implemented `{% empty %}` for empty querysets

### ✅ CSS - Make It Pretty
- Created custom CSS file (`blog/static/css/blog.css`)
- Added gradient background
- Styled posts with hover effects
- Made responsive design for mobile
- Used modern CSS features (flexbox, transitions, shadows)

### ✅ Template Extending
- Created base template (`base.html`) with blocks
- Extended base in child templates
- Used `{% extends %}` and `{% block %}`
- Organized templates for reusability

## Features

- 🎨 Modern, gradient design
- 📱 Responsive layout
- 🔗 Post detail pages
- ⏱️ Reading time estimates
- 📊 Dynamic post statistics
- ✨ Smooth hover animations

## Technologies Used
- Python 3
- Django 4.2
- HTML5
- CSS3
- SQLite Database

## Local Setup

1. Clone the repository
2. Create virtual environment: `python3 -m venv myvenv`
3. Activate: `source myvenv/bin/activate`
4. Install: `pip install -r requirements.txt`
5. Migrate: `python3 manage.py migrate`
6. Create superuser: `python3 manage.py createsuperuser`
7. Collect static: `python3 manage.py collectstatic`
8. Run: `python3 manage.py runserver`

