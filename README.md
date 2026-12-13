# WatchMate DRF API

An IMDB-style API clone built while learning Django REST Framework, from basics to advanced topics: JWT, Token authentication, Throttling, Pagination and Testing.

> **Status:** early stage. The project currently has the Django setup, a `Movie` model and the Django admin panel. The REST API endpoints are added step by step.

This guide is for **Ubuntu 22.04 and newer**.

## Tech stack

| Tool | Version |
|------|---------|
| Python | 3.12 or newer (developed on 3.14) |
| Django | 6.1.4 |
| Django REST Framework | 3.18.3 |
| Database | SQLite (built into Python, nothing to install) |

## Project structure

```
watchmate-drf-api/
├── manage.py              # Django command-line tool
├── watchmate/             # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── watchlist_app/         # Main app
    ├── models.py          # Movie model
    ├── admin.py           # Registers Movie in the admin panel
    ├── views.py
    ├── urls.py
    └── migrations/
```

---

## Setup guide

Follow the steps in order. Run every command in a terminal (open one with `Ctrl+Alt+T`).

### Step 1: Install Python

Django 6.1 needs **Python 3.12 or newer**.

Check the installed version:

```bash
python3 --version
```

**Ubuntu 24.04 or newer** comes with Python 3.12 or newer. Install the virtual environment and pip tools:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

**Ubuntu 22.04 or older** comes with an older Python. Install Python 3.12 from the deadsnakes PPA:

```bash
sudo apt update
sudo apt install software-properties-common
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.12 python3.12-venv
```

On these versions, use `python3.12` instead of `python3` in Step 4.

### Step 2: Install Git

```bash
git --version
```

If Git is not installed:

```bash
sudo apt install git
```

### Step 3: Clone the repository

With HTTPS (works for everyone):

```bash
git clone https://github.com/kouser-ahamed/watchmate-drf-api.git
```

Or with SSH (needs an SSH key added to your GitHub account):

```bash
git clone git@github.com:kouser-ahamed/watchmate-drf-api.git
```

Go into the project folder:

```bash
cd watchmate-drf-api
```

All the next commands run from inside this folder, the one that contains `manage.py`.

### Step 4: Create a virtual environment

A virtual environment keeps this project's packages separate from other Python projects on your computer.

```bash
python3 -m venv venv
```

This creates a `venv/` folder. It is listed in `.gitignore`, so it is never committed.

### Step 5: Activate the virtual environment

```bash
source venv/bin/activate
```

When it is active, the terminal prompt starts with `(venv)`.

Activate it again **every time you open a new terminal** to work on the project. To leave it, run `deactivate`.

### Step 6: Install Django and Django REST Framework

With the virtual environment active:

```bash
pip install --upgrade pip
pip install Django==6.1.4
pip install djangorestframework==3.18.3
```

pip also installs Django's dependencies (`asgiref` and `sqlparse`).

Check that both are installed:

```bash
python -m django --version
pip show djangorestframework
```

The first command should print `6.1.4`. The second should show `Version: 3.18.3`.

> Django REST Framework is already added to `INSTALLED_APPS` in `watchmate/settings.py` as `'rest_framework'`, so there is nothing to change in the settings.

### Step 7: Create the database

The database file (`db.sqlite3`) is not in the repository. Create it and its tables with:

```bash
python manage.py migrate
```

This creates `db.sqlite3` in the project folder, with the tables for Django's built-in apps and the `Movie` model.

### Step 8: Create an admin user

```bash
python manage.py createsuperuser
```

Enter a username, an email (optional, press Enter to skip) and a password. The password does not show while you type. That is normal.

### Step 9: Run the development server

```bash
python manage.py runserver
```

The server starts at http://127.0.0.1:8000/. Keep this terminal open while you use the project. Press `Ctrl+C` to stop the server.

### Step 10: Open the admin panel

1. Open http://127.0.0.1:8000/admin/ in a browser.
2. Log in with the user from Step 8.
3. Under **Watchlist_App**, click **Movies** to add, edit or delete movies.

> Opening http://127.0.0.1:8000/ shows a 404 page. That is expected for now, because only the `admin/` URL exists so far.

---

## Daily workflow

After the first setup, each time you work on the project:

```bash
cd watchmate-drf-api
source venv/bin/activate
python manage.py runserver
```

After pulling new changes from GitHub, also run:

```bash
python manage.py migrate
```

## Useful commands

| Command | What it does |
|---------|--------------|
| `python manage.py runserver` | Start the development server |
| `python manage.py makemigrations` | Create migration files after you change a model |
| `python manage.py migrate` | Apply migrations to the database |
| `python manage.py createsuperuser` | Create an admin user |
| `python manage.py shell` | Open a Python shell with the project loaded |
| `python manage.py test` | Run the tests |

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `python: command not found` | Use `python3` until the virtual environment is active |
| `The virtual environment was not created successfully because ensurepip is not available` | Run `sudo apt install python3-venv`, then repeat Step 4 |
| `ModuleNotFoundError: No module named 'django'` | The virtual environment is not active. Run Step 5, then try again |
| `no such table: watchlist_app_movie` | Run `python manage.py migrate` |
| `Error: That port is already in use.` | Another server is running. Stop it, or use another port: `python manage.py runserver 8001` |
| Django install fails with a Python version error | Your Python is older than 3.12. Follow the Ubuntu 22.04 part of Step 1 |

## Security note

`watchmate/settings.py` has a development `SECRET_KEY` and `DEBUG = True`. They are fine for learning on your own computer. Do not use them in production: move the secret key to an environment variable and set `DEBUG = False` before deploying.
