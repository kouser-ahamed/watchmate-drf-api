# Lesson 03: Movie list endpoint in plain Django

| | |
|---|---|
| **Commit** | `7316357` Add movie list JSON endpoint at /movie/list/ |
| **Date** | 2026-12-13 |
| **Installed** | Nothing new |

## Goal

Build the first API endpoint: `GET /movie/list/` returns all movies as JSON. This uses plain Django, without DRF.

## The idea in simple words

An API endpoint is like a waiter. The client asks for something, and the waiter brings it back in a standard format. Here that format is **JSON**, a text format that a browser, a mobile app and Python can all read.

Three parts work together:

- **URL**: which waiter do you call?
- **View**: what does the waiter do?
- **Model**: where does the food come from?

## How a request travels

```text
Browser: /movie/list/
  -> watchmate/urls.py       matches 'movie/'
  -> watchlist_app/urls.py   matches 'list/'
  -> movie_list(request)     reads the database
  -> JsonResponse            sends JSON back
```

## Code, line by line

### `watchmate/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('movie/', include('watchlist_app.urls')),
]
```

| Code | Meaning |
|------|---------|
| `import path, include` | `include` is new. It connects another `urls.py` file. |
| `path('movie/', include('watchlist_app.urls'))` | For a URL that starts with `movie/`, remove that part and let the app's `urls.py` match the rest. |

The long help comment at the top of this file was also deleted.

### `watchlist_app/urls.py`

```python
from django.urls import path, include
from watchlist_app.views import movie_list

urlpatterns = [
    path('list/', movie_list, name='movie_list'),
]
```

| Code | Meaning |
|------|---------|
| `from watchlist_app.views import movie_list` | Import the view function. |
| `path('list/', movie_list, ...)` | Run `movie_list` for `list/`. There are no `()`: Django calls the function later. |
| `name='movie_list'` | A label for this URL, so other code can refer to it. |

`include` is imported here but not used. It does no harm.

### `watchlist_app/views.py`

```python
from django.shortcuts import render

# Create your views here.

from watchlist_app.models import Movie
from django.http import JsonResponse


def movie_list(request):
    movies = Movie.objects.all()
    # print(movies.values())

    data = {"movies": list(movies.values())}
    return JsonResponse(data)
```

| Code | Meaning |
|------|---------|
| `from django.shortcuts import render` | Django's default import for HTML pages. It is not used here. |
| `from watchlist_app.models import Movie` | Import the model, to read its table. |
| `from django.http import JsonResponse` | Import the class that turns a dict into a JSON response. |
| `def movie_list(request):` | A view is a function. It receives the request and must return a response. |
| `movies = Movie.objects.all()` | Prepare a query for all movies. The result is a **QuerySet**. |
| `# print(movies.values())` | A debugging line that is turned off. |
| `movies.values()` | Give each movie as a dict instead of an object. |
| `list(...)` | Run the query and make a normal list. JSON cannot hold a QuerySet. |
| `{"movies": ...}` | Put the list inside a dict, under the key `movies`. |
| `return JsonResponse(data)` | Send the dict as JSON. |

## Try it

```bash
curl http://127.0.0.1:8000/movie/list/
```

With no movies in the database, the answer is:

```json
{"movies": []}
```

## What happens, step by step

Follow the data in `movie_list`, with one movie in the table:

```text
Movie.objects.all()      <QuerySet [<Movie: Avatar>]>              Python objects
movies.values()          <QuerySet [{'id': 1, 'name': 'Avatar'...}]>  dicts, still a QuerySet
list(movies.values())    [{'id': 1, 'name': 'Avatar', ...}]        a normal list
{"movies": [...]}        a dict with one key                       ready for JsonResponse
JsonResponse(data)       {"movies": [{"id": 1, ...}]}              JSON text for the client
```

Each step moves the data closer to plain text. JSON does not know what a `Movie` object is. It knows only text, numbers, true/false, null, lists and dicts.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `movie_list()` with brackets in `path` | `TypeError` when the server starts | Write `movie_list` |
| `JsonResponse([...])` with a list | `In order to allow non-dict objects to be serialized set the safe parameter to False.` | Put the list in a dict |
| `path('movie', ...)` without `/` | The URL becomes `/movielist/` | Write `'movie/'` |
| The view does not `return` | An error: the view returned `None` | Add `return` |

## Remember

- URL parts join: `movie/` + `list/` = `/movie/list/`.
- `/movie/` alone gives 404, because no pattern matches the empty rest.
- A QuerySet is lazy. The SQL runs when you use the data.

## Check yourself

Answer first. Then open the answer.

**1. Which file does Django read first for a URL?**

<details>
<summary>Show the answer</summary>

`watchmate/urls.py`, because `ROOT_URLCONF` points to it.

</details>

**2. Why do you need `list(...)` around `movies.values()`?**

<details>
<summary>Show the answer</summary>

`values()` still returns a QuerySet, and JSON cannot hold a QuerySet.

</details>

**3. `/movie/list/` works. Why does `/movie/` give 404?**

<details>
<summary>Show the answer</summary>

The prefix matches, but the app's `urls.py` has no pattern for the empty rest.

</details>

---

[Previous: Lesson 02](02-readme-setup-guide.md) | [All lessons](../README.md) | [Next: Lesson 04](04-movie-detail-json-endpoint.md)
