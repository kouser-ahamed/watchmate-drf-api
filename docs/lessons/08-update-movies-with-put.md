# Lesson 08: Update movies with PUT

| | |
|---|---|
| **Commit** | `4252af5` Add PUT update support to movie_details and MovieSerializer |
| **Date** | 2026-12-17 |
| **Installed** | Nothing new |

## Goal

Change an existing movie: `PUT /movie/1/`.

## The idea in simple words

Creating is like completing a new form. Updating is like taking an old form out of the folder, changing some answers and putting it back.

So an update needs **two things**: the old object and the new data. That is the whole difference:

```python
MovieSerializer(data=request.data)         # new data only: create
MovieSerializer(movie, data=request.data)  # old object + new data: update
```

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.active = validated_data.get('active', instance.active)
        instance.save()
        return instance
```

| Code | Meaning |
|------|---------|
| `def update(self, instance, validated_data):` | DRF calls this when `save()` must change an existing object. |
| `instance` | The movie as it is in the database now. |
| `validated_data.get('name', instance.name)` | Take the new name. If there is none, keep the old name. |
| `instance.save()` | Write the changes to the database. |
| `return instance` | Give the updated object back to DRF. |

### `watchlist_app/api/views.py`

```python
@api_view(['GET', 'PUT', 'DELETE'])

def movie_details(request, pk):
    if request.method == 'GET':
        movie = Movie.objects.get(pk=pk)
        serializer = MovieSerializer(movie)
        return Response(serializer.data)

    if request.method == 'PUT':
        movie = Movie.objects.get(pk=pk)
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
```

| Code | Meaning |
|------|---------|
| `@api_view(['GET', 'PUT', 'DELETE'])` | Allow three methods. |
| `movie = Movie.objects.get(pk=pk)` | First find the movie to change. |
| `MovieSerializer(movie, data=request.data)` | Give both the old object and the new data. |
| `serializer.save()` | An object was given, so this calls `update()`. |
| `status.HTTP_200_OK` | 200: success. Nothing new was created. |

## How `save()` chooses

| Serializer call | `save()` runs |
|-----------------|---------------|
| `MovieSerializer(data=...)` | `create()` |
| `MovieSerializer(movie, data=...)` | `update()` |

## A bug in this commit

`DELETE` is in the allowed list, but no code handles it. The function then returns `None`, and Django raises:

```text
AssertionError: Expected a `Response`, `HttpResponse` or `StreamingHttpResponse` to be returned from the view, but received a `<class 'NoneType'>`
```

Lesson 09 adds the missing code.

## What happens, step by step

The table has `{id: 1, name: "Avatar", description: "Blue", active: true}`. The client sends PUT `/movie/1/` with `{"name": "Avatar 2", "description": "Water", "active": false}`:

1. `Movie.objects.get(pk=1)` finds the old movie. It becomes `instance`.
2. `is_valid()` checks the new data.
3. `save()` sees an instance, so it calls `update(instance, validated_data)`.
4. Each line changes one attribute:

```text
instance.name         "Avatar"  becomes  "Avatar 2"
instance.description  "Blue"    becomes  "Water"
instance.active       True      becomes  False
```

5. Until now only the Python object has changed. `instance.save()` writes it to the database.
6. The id is still `1`. No new row was made.

**How `.get('name', instance.name)` works:** a dict's `.get(key, fallback)` returns the fallback when the key is missing. So a missing field keeps its old value.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| You forget `movie` in `MovieSerializer(data=...)` | PUT creates a **new** movie | Pass `movie` first |
| No `instance.save()` | The answer looks right, but the database keeps the old data | Call `save()` |
| No `return instance` | An `AssertionError` from DRF | Return it |
| PUT with only one field | 400 `This field is required.` | Send all required fields |

## Remember

- PUT needs every required field. `{"name": "Z"}` alone gives `400`.
- For a partial change, DRF has `partial=True`. It is normally used with PATCH.
- Every path through a view must return a response.

## Check yourself

Answer first. Then open the answer.

**1. How does `save()` know whether to create or update?**

<details>
<summary>Show the answer</summary>

It checks whether you gave the serializer an existing object.

</details>

**2. `update()` can handle missing fields. Why does PUT with one field still fail?**

<details>
<summary>Show the answer</summary>

`is_valid()` runs first and reports the missing required fields, so `update()` never runs.

</details>

**3. Why does DELETE crash in this commit?**

<details>
<summary>Show the answer</summary>

The method is allowed, but no code handles it, so the view returns `None`.

</details>

---

[Previous: Lesson 07](07-create-movies-with-post.md) | [All lessons](../README.md) | [Next: Lesson 09](09-delete-movies.md)
