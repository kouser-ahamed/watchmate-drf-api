# Lesson 06: First serializer and DRF views

| | |
|---|---|
| **Commit** | `ea12afe` Add DRF serializer, views, and URLs for movie endpoints |
| **Date** | 2026-12-13 |
| **Installed** | Nothing new |

## Goal

Replace the hand-written dicts with a serializer, and replace the plain Django views with DRF views.

## The idea in simple words

A serializer is a **translator**. Your database speaks "Python objects". Your clients speak "JSON". The serializer stands between them.

```text
Movie object  --->  MovieSerializer  --->  {"id": 1, "name": "Avatar", ...}
```

In Lesson 04 you did this translation by hand in each view. Now you describe it once, in one class, and use it everywhere.

## What changed

- A new folder, `watchlist_app/api/`, holds the API code: `serializers.py`, `views.py` and `urls.py`.
- `watchlist_app/urls.py` moved to `watchlist_app/api/urls.py`.
- The old views in `watchlist_app/views.py` were commented out and kept for reference.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
from rest_framework import serializers

class MovieSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    description = serializers.CharField()
    active = serializers.BooleanField()
```

| Code | Meaning |
|------|---------|
| `from rest_framework import serializers` | Import DRF's serializer tools. |
| `class MovieSerializer(serializers.Serializer):` | Describe what a movie looks like in JSON. |
| `id = serializers.IntegerField(read_only=True)` | Show the id in the output. Ignore it in the input. |
| `name = serializers.CharField()` | Text. It is required in the input. |
| `description = serializers.CharField()` | Text. It is also required. |
| `active = serializers.BooleanField()` | True or false. |

### `watchlist_app/api/views.py`

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response
from watchlist_app.models import Movie
from watchlist_app.api.serializers import MovieSerializer

@api_view(['GET'])
def movie_list(request):
    movies = Movie.objects.all()
    serializer = MovieSerializer(movies, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def movie_details(request, pk):
    movie = Movie.objects.get(pk=pk)
    serializer = MovieSerializer(movie)
    return Response(serializer.data)
```

| Code | Meaning |
|------|---------|
| `import api_view` | A decorator that turns a function into a DRF view. |
| `import Response` | DRF's response. It can become JSON or a browser page. |
| `@api_view(['GET'])` | Allow only GET. Any other method gets `405 Method Not Allowed`. |
| `movies = Movie.objects.all()` | Get all movies. |
| `MovieSerializer(movies, many=True)` | Convert many objects. `many=True` tells DRF to loop over them. |
| `serializer.data` | The converted result: lists and dicts that are ready for JSON. |
| `return Response(serializer.data)` | Send it. |
| `MovieSerializer(movie)` | Convert one object. There is no `many=True` here. |

### The URLs

```python
# watchlist_app/api/urls.py
from watchlist_app.api.views import movie_details, movie_list

# watchmate/urls.py
path('movie/', include('watchlist_app.api.urls')),
```

Both imports now point to the `api` folder. The public URLs did not change.

## Before and after

| Plain Django | DRF |
|--------------|-----|
| A dict written by hand | `MovieSerializer(movie).data` |
| `JsonResponse(data)` | `Response(serializer.data)` |
| `{"movies": [...]}` | `[...]`, because the list is sent directly |
| JSON only | JSON and a browsable page |

## What happens, step by step

Request: `GET /movie/1/`

1. `@api_view(['GET'])` checks the method. GET is allowed.
2. `Movie.objects.get(pk=1)` returns `<Movie: Avatar>`.
3. `MovieSerializer(movie)` receives the object. Nothing is converted yet.
4. `serializer.data` does the work. For each field, it reads the attribute with the same name:

```text
field id           reads movie.id           1
field name         reads movie.name         "Avatar"
field description  reads movie.description  "Blue"
field active       reads movie.active       True
```

5. `Response(...)` looks at who is asking. `curl` gets JSON. A browser gets an HTML page.

**Why `many=True`?** Without it, the serializer thinks it has one movie and looks for `.name` on the whole QuerySet. A QuerySet has no `name`. With `many=True`, it repeats step 4 for each movie.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| No `many=True` for a QuerySet | `Got AttributeError when attempting to get a value for field 'name'` | Add `many=True` |
| `return Response(serializer)` | An error, because it is not plain data | Use `serializer.data` |
| No `@api_view` above the function | `.accepted_renderer not set on Response` | Add the decorator |
| A typo in a field name | `AttributeError` for that field | Use the model's name |

## Remember

- **Serialization** means: model object, to Python dict, to JSON.
- Use `many=True` for a QuerySet or a list.
- Open the URL in a browser to see the browsable API.

## Check yourself

Answer first. Then open the answer.

**1. What does `read_only=True` on `id` mean?**

<details>
<summary>Show the answer</summary>

The id appears in the output. If a client sends an id, DRF ignores it.

</details>

**2. When does the real conversion happen?**

<details>
<summary>Show the answer</summary>

When you read `serializer.data`.

</details>

**3. What does a POST request return in this commit?**

<details>
<summary>Show the answer</summary>

405, because `@api_view` allows only GET.

</details>

---

[Previous: Lesson 05](05-install-django-rest-framework.md) | [All lessons](../README.md) | [Next: Lesson 07](07-create-movies-with-post.md)
