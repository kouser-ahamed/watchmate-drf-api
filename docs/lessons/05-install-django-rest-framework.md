# Lesson 05: Install Django REST Framework

| | |
|---|---|
| **Commit** | `6894ffc` Add Django REST Framework to installed apps and README |
| **Date** | 2026-12-13 |
| **Installed** | Django REST Framework 3.18.3 |

## Goal

Install Django REST Framework (DRF). DRF adds serializers, validation, API views and a browser page for testing.

## The idea in simple words

In Lessons 03 and 04 you built JSON by hand. That is like cooking every meal without tools. It works, but it is slow, and you must check everything yourself.

DRF is a set of kitchen tools for APIs:

| Task | Plain Django | With DRF |
|------|--------------|----------|
| Object to JSON | Write a dict by hand | Serializer |
| Check incoming data | Write many `if` lines | `is_valid()` |
| Read a JSON body | Parse `request.body` yourself | `request.data` |
| Test in the browser | Raw JSON only | A page with forms |

## Install

```bash
source menv/bin/activate
pip install djangorestframework==3.18.3
```

| Command | Meaning |
|---------|---------|
| `source menv/bin/activate` | Activate the environment first. Otherwise the package goes to the wrong place. |
| `pip install djangorestframework==3.18.3` | Install this exact version. |

Check it:

```bash
pip show djangorestframework
```

## Code, line by line

### `watchmate/settings.py`

```python
INSTALLED_APPS = [
    ...
    'django.contrib.staticfiles',
    'watchlist_app',
    'rest_framework',
]
```

| Code | Meaning |
|------|---------|
| `'rest_framework'` | Activate DRF in this project. Django can now find DRF's templates and static files for the browsable API. |

### `README.md`

The version table and the install step now include DRF 3.18.3.

## What happens, step by step

1. `pip install` downloads the package and copies it into `menv/`. Python can now import it.
2. `'rest_framework'` in `INSTALLED_APPS` tells Django that the package belongs to this project.
3. Django now also looks inside DRF for HTML templates, CSS and JavaScript.
4. The browsable API needs those files. Without step 2, its page cannot load its templates.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `pip install rest_framework` | Not the package you want | `pip install djangorestframework` |
| `'djangorestframework'` in `INSTALLED_APPS` | `ModuleNotFoundError` | Write `'rest_framework'` |
| Missing comma after `'watchlist_app'` | Python joins the two strings into one wrong name | Add the comma |
| Installed outside the environment | `No module named 'rest_framework'` | Activate, then install again |

## Remember

- The three names are different:

| Where | Name |
|-------|------|
| `pip install` | `djangorestframework` |
| `INSTALLED_APPS` | `'rest_framework'` |
| Python import | `from rest_framework import ...` |

- Installing a package and adding it to `INSTALLED_APPS` are two separate steps.

## Check yourself

Answer first. Then open the answer.

**1. Is `pip install` enough to use the browsable API?**

<details>
<summary>Show the answer</summary>

No. You must also add `'rest_framework'` to `INSTALLED_APPS`.

</details>

**2. Does DRF replace Django?**

<details>
<summary>Show the answer</summary>

No. It is built on top of Django. Models, URLs and migrations stay the same.

</details>

---

[Previous: Lesson 04](04-movie-detail-json-endpoint.md) | [All lessons](../README.md) | [Next: Lesson 06](06-first-drf-serializer-and-views.md)
