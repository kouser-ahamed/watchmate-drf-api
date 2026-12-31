# Lesson 07: Create movies with POST

| | |
|---|---|
| **Commit** | `bed62ef` Add POST support and create method to movie_list and MovieSerializer |
| **Date** | 2026-12-17 |
| **Installed** | Nothing new |

## Goal

Create a movie through the API: `POST /movie/list/`.

## The idea in simple words

Until now the API could only **show** movies. Now it can **accept** them. This is the translator working in the other direction.

You must never trust data from outside. Think of a security desk at an airport:

1. The passenger arrives: `data=request.data`.
2. The desk checks the passenger: `is_valid()`.
3. A good passenger goes through: `save()` and 201.
4. A bad passenger is sent back with a reason: `errors` and 400.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
from watchlist_app.models import Movie

    def create(self, validated_data):
        return Movie.objects.create(**validated_data)
```

| Code | Meaning |
|------|---------|
| `from watchlist_app.models import Movie` | The serializer now needs the model, to save data. |
| `def create(self, validated_data):` | DRF calls this method when `save()` must make a new object. |
| `validated_data` | A dict with input that passed validation. |
| `**validated_data` | Unpack the dict: `{"name": "X"}` becomes `name="X"`. |
| `Movie.objects.create(...)` | Insert a new row and return the new object. |

### `watchlist_app/api/views.py`

```python
from rest_framework import status

@api_view(['GET', 'POST'])
def movie_list(request):

    if request.method == 'GET':
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
```

| Code | Meaning |
|------|---------|
| `from rest_framework import status` | Readable names for status codes. |
| `@api_view(['GET', 'POST'])` | The view now accepts both methods. |
| `if request.method == 'GET':` | Run the old code for reading. |
| `if request.method == 'POST':` | Run the new code for creating. |
| `request.data` | The body of the request, already parsed from JSON. |
| `MovieSerializer(data=request.data)` | Give input to the serializer. `data=` means "check this input". |
| `serializer.is_valid()` | Run all checks. Return `True` or `False`. |
| `serializer.save()` | No existing object was given, so this calls `create()`. |
| `status.HTTP_201_CREATED` | 201: a new object was made. |
| `serializer.errors` | A dict that explains each problem. |
| `status.HTTP_400_BAD_REQUEST` | 400: the client sent bad data. |

## Try it

```bash
curl -X POST http://127.0.0.1:8000/movie/list/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Avatar", "description": "Blue", "active": true}'
```

Success gives `201`. If you send only `{"name": "X"}`, the answer is `400`:

```json
{"description": ["This field is required."], "active": ["This field is required."]}
```

## What happens, step by step

The client sends `{"name": "Avatar", "description": "Blue", "active": true}`:

```text
request.data        {'name': 'Avatar', 'description': 'Blue', 'active': True}
is_valid()          True
validated_data      {'name': 'Avatar', 'description': 'Blue', 'active': True}
save()              no old object, so call create(validated_data)
**validated_data    name='Avatar', description='Blue', active=True
Movie.objects.create(name='Avatar', description='Blue', active=True)
                    a new row with id 1
serializer.data     {'id': 1, 'name': 'Avatar', 'description': 'Blue', 'active': True}
```

The client sent no `id`, but the answer has one. The database made it. This is why it is useful to send the new object back.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `MovieSerializer(request.data)` without `data=` | An `AssertionError` when you call `is_valid()` | Write `data=request.data` |
| `save()` before `is_valid()` | ``You must call `.is_valid()` before calling `.save()`.`` | Check first |
| POST to `/movie/list` without the last `/` | `RuntimeError` about `APPEND_SLASH` | Add the `/` |
| Single quotes inside the JSON | `JSON parse error - Expecting property name enclosed in double quotes` | Use double quotes |

## Remember

- The order is always: `data=`, then `is_valid()`, then `save()`.
- You must call `is_valid()` before you read `errors` or call `save()`.
- **Deserialization** means: JSON, to Python dict, to validation, to model object.

## Check yourself

Answer first. Then open the answer.

**1. What is the difference between `request.data` and `validated_data`?**

<details>
<summary>Show the answer</summary>

`request.data` is raw input. `validated_data` has passed all checks.

</details>

**2. The client sends `"id": 99`. Which id does the new movie get?**

<details>
<summary>Show the answer</summary>

The next automatic id. The `id` field is read-only, so 99 is ignored.

</details>

**3. Why is the status 201 and not 200?**

<details>
<summary>Show the answer</summary>

201 says that something new was created.

</details>

---

[Previous: Lesson 06](06-first-drf-serializer-and-views.md) | [All lessons](../README.md) | [Next: Lesson 08](08-update-movies-with-put.md)
