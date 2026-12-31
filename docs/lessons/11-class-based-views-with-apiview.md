# Lesson 11: Class-based views with APIView

| | |
|---|---|
| **Commit** | `544dff7` Refactor movie views to class-based APIView (MovieListAV, MovieDetailAV) |
| **Date** | 2026-12-18 |
| **Installed** | Nothing new |

## Goal

Change the function views into class-based views. The API behaves the same, but the code is better organised.

## The idea in simple words

The function views became long lists of `if request.method == ...`. A class gives each method its own room:

```text
Function: one big room           Class: separate rooms
  if GET ...                       get()
  if POST ...                      post()
```

You only name the rooms correctly. DRF reads the request method and opens the right door. Nothing changes for the client: same URLs, same JSON.

## Code, line by line

### `watchlist_app/api/views.py`: the list class

```python
from django.db.migrations import serializer
from rest_framework import status
# from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from watchlist_app.models import Movie
from watchlist_app.api.serializers import MovieSerializer


class MovieListAV(APIView):

    def get(self, request):
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return (Response(serializer.data, status=status.HTTP_201_CREATED))
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
```

| Code | Meaning |
|------|---------|
| `from django.db.migrations import serializer` | Not needed. It looks like an accidental editor auto-import. The local variable `serializer` is something else. |
| `# from rest_framework.decorators import api_view` | Turned off, because classes do not use this decorator. |
| `from rest_framework.views import APIView` | The base class for DRF class views. |
| `class MovieListAV(APIView):` | One class for `/movie/list/`. `AV` is short for APIView. |
| `def get(self, request):` | DRF runs this for GET. The `if request.method` check is gone. |
| `def post(self, request):` | DRF runs this for POST. |
| `return (Response(...))` | The outer brackets do nothing. |

### The detail class

```python
class MovieDetailAV(APIView):
    def get(self, request, pk):
        try:
            movie = Movie.objects.get(pk=pk)
        except Movie.DoesNotExist:
            return Response({'error': 'Movie not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = MovieSerializer(movie)
        return Response(serializer.data)

    def put(self, request, pk):
        movie = Movie.objects.get(pk=pk)
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        movie = Movie.objects.get(pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
```

| Code | Meaning |
|------|---------|
| `class MovieDetailAV(APIView):` | One class for `/movie/<id>/`. |
| `def get(self, request, pk):` | `self` is the view object. `pk` comes from the URL. |
| `def put(...)`, `def delete(...)` | The same logic as in Lessons 08 and 09, now in separate methods. |

The old function views stay in the file as comments.

### `watchlist_app/api/urls.py`

```python
urlpatterns = [
    path('list/', MovieListAV.as_view(), name='movie_list'),
    path('<int:pk>/', MovieDetailAV.as_view(), name='movie_details')
]
```

| Code | Meaning |
|------|---------|
| `.as_view()` | `path()` needs a function. This method makes one from the class. |

## Function view and class view

| Function view | Class view |
|---------------|------------|
| `@api_view(['GET', 'POST'])` | `class MovieListAV(APIView)` |
| `if request.method == 'GET':` | `def get(self, request):` |
| `movie_list` in `urls.py` | `MovieListAV.as_view()` in `urls.py` |

## What happens, step by step

Request: `POST /movie/list/`

1. `urls.py` matches `list/`. The function made by `as_view()` starts.
2. It creates a new `MovieListAV` object for this request. This is `self`.
3. `APIView` prepares the request, so that `request.data` works.
4. It changes the method name to lowercase: `POST` becomes `post`.
5. It looks for a method with that name. `post` exists, so it runs.
6. If the name did not exist, the answer would be 405.

**Why two classes?** One class serves one URL pattern. `/movie/list/` has no `pk`, but `/movie/<int:pk>/` has one. Their methods need different parameters.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `MovieListAV` without `.as_view()` | `View.__init__() takes 1 positional argument but 2 were given` | Add `.as_view()` |
| You forget `self` | `TypeError` about the number of arguments | `def get(self, request):` |
| `def GET(self, request)` | 405, because DRF looks for `get` | Use lowercase |
| You forget `pk` in the detail class | `TypeError`: unexpected keyword argument `pk` | Add `pk` |

## Remember

- Method names must be lowercase: `get`, `post`, `put`, `delete`.
- A method you did not write, such as `patch`, returns `405` by itself.
- Do not forget the `()` after `as_view`.

## Check yourself

Answer first. Then open the answer.

**1. What replaces `if request.method == 'GET'`?**

<details>
<summary>Show the answer</summary>

A method named `get` in the class.

</details>

**2. What must you write to support PATCH?**

<details>
<summary>Show the answer</summary>

A `patch(self, request, pk)` method.

</details>

**3. Did the client have to change anything?**

<details>
<summary>Show the answer</summary>

No. The URLs and the answers are the same.

</details>

---

[Previous: Lesson 10](10-handle-missing-movie-with-404.md) | [All lessons](../README.md) | [Next: Lesson 12](12-field-and-object-validation.md)
