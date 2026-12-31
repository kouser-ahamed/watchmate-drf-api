# Lesson 01: Project setup and the Movie model

| | |
|---|---|
| **Commit** | `7144a34` Initial commit: Django project setup with Movie model |
| **Date** | 2026-12-13 |
| **Installed** | Django 6.1.4 (with `asgiref` and `sqlparse`) |

## Goal

Create the Django project, create the first app, and describe a movie as a database table.

## The idea in simple words

Think of a restaurant.

- The **project** (`watchmate`) is the building: address, electricity, house rules. In code, that is the settings.
- An **app** (`watchlist_app`) is one department, such as the kitchen. It does one job.
- A **model** (`Movie`) is a blank form. It says what you must write down about each movie.
- The **database table** is the folder with all the completed forms. One form is one row.
- A **migration** is the instruction "please print this new form". Until you run it, the form exists only as an idea in Python.

The model and the table are two views of the same thing:

| Python | Database |
|--------|----------|
| class `Movie` | table `watchlist_app_movie` |
| attribute `name` | column `name` |
| one `Movie` object | one row |

## Commands behind this commit

Git does not record terminal commands. These are the standard commands that produce these files:

```bash
python3 -m venv menv                     # create a virtual environment named menv
source menv/bin/activate                 # turn it on for this terminal
pip install Django                       # install Django (this project uses 6.1.4)
django-admin startproject watchmate .    # create manage.py and the watchmate/ folder
python manage.py startapp watchlist_app  # create the watchlist_app/ folder
python manage.py makemigrations          # write migrations/0001_initial.py
python manage.py migrate                 # create the tables in db.sqlite3
python manage.py createsuperuser         # create a login for the admin panel
```

## The files

| File | Job | Written by |
|------|-----|------------|
| `manage.py` | Runs project commands such as `runserver` and `migrate` | Django |
| `watchmate/settings.py` | All project settings | Django, then edited |
| `watchmate/urls.py` | The first place Django looks when a URL arrives | Django |
| `watchmate/wsgi.py`, `watchmate/asgi.py` | Entry points for a real web server | Django |
| `watchlist_app/models.py` | Database tables as Python classes | You |
| `watchlist_app/admin.py` | Chooses which models the admin panel shows | You |
| `watchlist_app/views.py`, `urls.py`, `tests.py` | Empty or almost empty for now | Django / you |
| `watchlist_app/apps.py` | The app's own configuration | Django |
| `watchlist_app/migrations/0001_initial.py` | Instructions to create the `Movie` table | `makemigrations` |
| `__init__.py` | Marks a folder as a Python package | Django |
| `.gitignore` | Files that Git must not save | You |
| `LEARNING.md` | A list of learning videos (removed in Lesson 02) | You |

## Code, line by line

### `watchlist_app/models.py`

```python
from django.db import models

# Create your models here.
class Movie(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
```

| Code | Meaning |
|------|---------|
| `from django.db import models` | Import Django's tools for building tables. |
| `class Movie(models.Model):` | Create a class that inherits from `models.Model`. This makes it a table and gives it `Movie.objects`. |
| `name = models.CharField(max_length=50)` | A text column. The longest allowed text is 50 characters. |
| `description = models.CharField(max_length=200)` | A text column of up to 200 characters. |
| `active = models.BooleanField(default=True)` | A true/false column. If no value is given, it is `True`. |
| `def __str__(self):` | Python calls this method when it needs the object as text. |
| `return self.name` | Show the movie's name. Without this, the admin shows `Movie object (1)`. |

There is no `id` line. Django adds an `id` primary key by itself.

### `watchlist_app/admin.py`

```python
from django.contrib import admin

from watchlist_app.models import Movie
# Register your models here.
admin.site.register(Movie)
```

| Code | Meaning |
|------|---------|
| `from django.contrib import admin` | Import Django's ready-made admin panel. |
| `from watchlist_app.models import Movie` | Import the model from this app. |
| `admin.site.register(Movie)` | Show `Movie` in the admin panel, with pages to add, edit and delete. |

### `watchlist_app/migrations/0001_initial.py`

```python
class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Movie',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=50)),
                ('description', models.CharField(max_length=200)),
                ('active', models.BooleanField(default=True)),
            ],
        ),
    ]
```

| Code | Meaning |
|------|---------|
| `initial = True` | This is the first migration of the app. |
| `dependencies = []` | No other migration must run before this one. |
| `operations = [...]` | The list of database changes. |
| `migrations.CreateModel(name='Movie', ...)` | Create the table. Its name in the database is `watchlist_app_movie`. |
| `models.BigAutoField(... primary_key=True ...)` | The automatic `id`: a big number that goes up by itself. |

### `watchmate/settings.py`: the important parts

| Setting | Meaning |
|---------|---------|
| `BASE_DIR = Path(__file__).resolve().parent.parent` | The project folder. `__file__` is `settings.py`; go up two levels. |
| `SECRET_KEY` | Used to sign sessions and tokens. A production key must stay secret. |
| `DEBUG = True` | Show detailed error pages. Use only on your own computer. |
| `ALLOWED_HOSTS = []` | Domain names that may serve the site. Empty is fine for local work with `DEBUG = True`. |
| `INSTALLED_APPS` | The active apps. `'watchlist_app'` was added here, so Django can find its models. |
| `MIDDLEWARE` | Steps that every request and response pass through, such as sessions and CSRF protection. |
| `ROOT_URLCONF = 'watchmate.urls'` | The file where URL matching starts. |
| `TEMPLATES` | How Django finds and renders HTML templates. |
| `DATABASES` | Use SQLite and store the data in `db.sqlite3`. |
| `AUTH_PASSWORD_VALIDATORS` | Rules that reject weak passwords. |
| `LANGUAGE_CODE`, `TIME_ZONE`, `USE_I18N`, `USE_TZ` | Language and time settings. |
| `STATIC_URL = 'static/'` | The URL prefix for CSS, JavaScript and images. |
| `MAILERS` | Print emails in the terminal instead of sending them. |

### `watchmate/urls.py`

```python
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
```

| Code | Meaning |
|------|---------|
| `from django.urls import path` | Import the function that connects a URL to code. |
| `urlpatterns = [...]` | The list Django reads from top to bottom to find a match. |
| `path('admin/', admin.site.urls)` | Send URLs that start with `/admin/` to the admin panel. |

### `manage.py`

| Code | Meaning |
|------|---------|
| `os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'watchmate.settings')` | Tell Django which settings file to use. |
| `execute_from_command_line(sys.argv)` | Run the command you typed, for example `migrate`. |
| `if __name__ == '__main__':` | Run `main()` only when the file is started directly. |

## Try it

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/`, log in, and add a movie.

## What happens, step by step

You add a movie in the admin panel:

1. You wrote the class `Movie` in `models.py`. The database knows nothing about it yet.
2. `makemigrations` compared your models with the old migrations. It wrote the difference to `0001_initial.py`.
3. `migrate` read that file and ran SQL to create the table.
4. `admin.site.register(Movie)` told the admin panel to build a form from the model.
5. You fill in the form and press **Save**. Django runs an SQL `INSERT`, and the database gives the row the id `1`.
6. The admin list needs a text for this row. It calls `__str__`, which returns `self.name`. You see `Avatar`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| The virtual environment is not active | `ModuleNotFoundError: No module named 'django'` | `source menv/bin/activate` |
| The app is not in `INSTALLED_APPS` | `makemigrations` finds no changes | Add `'watchlist_app'` |
| You ran `makemigrations` but not `migrate` | `no such table: watchlist_app_movie` | Run `migrate` |
| `CharField()` without `max_length` for a short text | No length limit is set | Write `max_length=...` |

## Remember

- A **project** holds settings. An **app** holds one feature.
- `makemigrations` writes the plan. `migrate` changes the database.
- `.gitignore` keeps `menv/`, `db.sqlite3` and `.env` out of Git.

## Check yourself

Answer first. Then open the answer.

**1. What is the difference between `makemigrations` and `migrate`?**

<details>
<summary>Show the answer</summary>

`makemigrations` writes a file with the plan. `migrate` runs the plan and changes the database.

</details>

**2. You did not write an `id` field. Where does the id come from?**

<details>
<summary>Show the answer</summary>

Django adds an automatic primary key to every model that does not define one.

</details>

**3. What does the admin show if you remove `__str__`?**

<details>
<summary>Show the answer</summary>

`Movie object (1)` instead of the movie's name.

</details>

---

[All lessons](../README.md) | [Next: Lesson 02](02-readme-setup-guide.md)
