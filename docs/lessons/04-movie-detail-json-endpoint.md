# Lesson 04: Movie detail endpoint in plain Django

| | |
|---|---|
| **Commit** | `d6781aa` Add movie detail JSON endpoint at /movie/<id>/ |
| **Date** | 2026-12-13 |
| **Installed** | Nothing new |

## Goal

Return one movie by its id: `GET /movie/1/`.

## The idea in simple words

The list view shows the whole shelf. The detail view takes one item from the shelf. To take one item you need its number, and that number comes from the URL.

You could write `/movie/1/`, `/movie/2/` and so on by hand, but new movies arrive all the time. `<int:pk>` is a **placeholder**. One pattern works for every movie.

## Code, line by line

### `watchlist_app/urls.py`

```python
from watchlist_app.views import movie_details, movie_list

urlpatterns = [
    path('list/', movie_list, name='movie_list'),
    path('<int:pk>/', movie_details, name='movie_details')
]
```

| Code | Meaning |
|------|---------|
| `import movie_details, movie_list` | Import both views. |
| `<int:pk>` | Capture a whole number from the URL. Name it `pk` (primary key). |
| `movie_details` | The view to run. Django calls it as `movie_details(request, pk=1)` for `/movie/1/`. |

### `watchlist_app/views.py`

```python
def movie_details(request, pk):
    movie = Movie.objects.get(pk=pk)
    data = {
        "id": movie.id,
        "name": movie.name,
        "description": movie.description,
        "active": movie.active,
    }

    return JsonResponse(data)
```

| Code | Meaning |
|------|---------|
| `def movie_details(request, pk):` | The name `pk` must match the name in `<int:pk>`. |
| `Movie.objects.get(pk=pk)` | Find exactly one movie. The left `pk` is the model's primary key. The right `pk` is the value from the URL. |
| `data = {...}` | Copy each field into a dict by hand. |
| `return JsonResponse(data)` | Send the dict as JSON. |

## `all()` and `get()`

| Method | Returns | When nothing matches |
|--------|---------|----------------------|
| `Movie.objects.all()` | A QuerySet with many objects | An empty QuerySet |
| `Movie.objects.get(pk=1)` | One object | Raises `Movie.DoesNotExist` |

## Problems left in this version

- An unknown id, such as `/movie/9/`, raises `Movie.DoesNotExist` and the server answers 500. Lesson 10 fixes this for GET.
- You write every field by hand. If the model changes, this dict must change too. Serializers solve this in Lesson 06.

## Try it

```bash
curl http://127.0.0.1:8000/movie/1/
```

## What happens, step by step

Request: `GET /movie/7/`

1. `watchmate/urls.py` matches `movie/`. The rest is `7/`.
2. `list/` does not match `7/`. Django tries the next pattern.
3. `<int:pk>/` matches. Django converts the text `"7"` to the number `7`.
4. Django calls `movie_details(request, pk=7)`.
5. `Movie.objects.get(pk=7)` runs SQL that is similar to `SELECT ... WHERE id = 7`.
6. The view copies the fields into a dict and returns JSON.

About `get(pk=pk)`: the two names look the same, but they are different things.

```text
get( pk   =   pk )
     ^        ^
     |        the variable that holds 7
     the column to search
```

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `<int:id>` in the URL, but `pk` in the function | `TypeError`: unexpected keyword argument `id` | Use the same name |
| `JsonResponse(movie)` | `TypeError`, because a `Movie` is not a dict | Build a dict first |
| `filter(pk=pk)` in place of `get(pk=pk)` | You get a QuerySet, not one movie | Use `get` |

## Remember

- `<int:pk>` accepts only numbers, so `/movie/abc/` gives 404.
- The URL parameter name and the function parameter name must be the same.

## Check yourself

Answer first. Then open the answer.

**1. What happens for `/movie/abc/`?**

<details>
<summary>Show the answer</summary>

404. `<int:pk>` accepts only numbers, so no pattern matches and the view does not run.

</details>

**2. What happens for `/movie/999/` when that movie does not exist?**

<details>
<summary>Show the answer</summary>

`get()` raises `Movie.DoesNotExist`, and the server answers 500.

</details>

**3. Why does `list/` not go to the detail view?**

<details>
<summary>Show the answer</summary>

`list` is not a number, so `<int:pk>` cannot match it.

</details>

---

[Previous: Lesson 03](03-movie-list-json-endpoint.md) | [All lessons](../README.md) | [Next: Lesson 05](05-install-django-rest-framework.md)
