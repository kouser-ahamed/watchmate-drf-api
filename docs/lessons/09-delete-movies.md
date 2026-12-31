# Lesson 09: Delete movies with DELETE

| | |
|---|---|
| **Commit** | `23e7976` Add DELETE support to movie_details view |
| **Date** | 2026-12-17 |
| **Installed** | Nothing new |

## Goal

Delete a movie: `DELETE /movie/1/`. This also fixes the missing DELETE code from Lesson 08.

## The idea in simple words

Delete is the shortest of the four actions: find the row, remove it, say "done".

The special part is the answer. After a delete there is nothing left to show. Status **204 No Content** says exactly that: "It worked, and I have nothing to send you."

## Code, line by line

### `watchlist_app/api/views.py`

```python
    if request.method == 'DELETE':
        movie = Movie.objects.get(pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
```

| Code | Meaning |
|------|---------|
| `if request.method == 'DELETE':` | Run only for a DELETE request. |
| `movie = Movie.objects.get(pk=pk)` | Find the movie. |
| `movie.delete()` | Remove its row from the database. |
| `Response(status=status.HTTP_204_NO_CONTENT)` | 204: success, with nothing to send back. |

No serializer is needed, because no data comes in or goes out.

## CRUD is now complete

| Action | Method | URL | Success |
|--------|--------|-----|---------|
| Create | POST | `/movie/list/` | 201 |
| Read all | GET | `/movie/list/` | 200 |
| Read one | GET | `/movie/<id>/` | 200 |
| Update | PUT | `/movie/<id>/` | 200 |
| Delete | DELETE | `/movie/<id>/` | 204 |

## Try it

```bash
curl -i -X DELETE http://127.0.0.1:8000/movie/1/
```

`-i` shows the status line. You need it here, because the body is empty.

## What happens, step by step

Request: `DELETE /movie/1/`

1. `@api_view` allows DELETE.
2. The checks for GET and PUT are false, so Python skips those blocks.
3. `request.method == 'DELETE'` is true.
4. `get(pk=1)` finds the movie.
5. `movie.delete()` runs an SQL `DELETE` for that row.
6. The client gets 204 with an empty body.

A `GET /movie/1/` after this finds no row. In this commit that is still a 500. Lesson 10 makes it a 404.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `Movie.delete()` with a capital M | An error, because you called it on the class | Use the object: `movie.delete()` |
| `Movie.objects.all().delete()` | **Every** movie is deleted | Get one object first |
| You expect JSON after a delete | An empty body | Check the status code instead |

## Remember

- CRUD means Create, Read, Update, Delete.
- A deleted row is gone. There is no undo.

## Check yourself

Answer first. Then open the answer.

**1. Why does DELETE not use a serializer?**

<details>
<summary>Show the answer</summary>

No data must be checked, and no data is sent back.

</details>

**2. What does the client get for a second `DELETE /movie/1/`?**

<details>
<summary>Show the answer</summary>

A 500, because `get()` raises `DoesNotExist` and nobody catches it.

</details>

**3. Which letter of CRUD does PUT do?**

<details>
<summary>Show the answer</summary>

U, for Update.

</details>

---

[Previous: Lesson 08](08-update-movies-with-put.md) | [All lessons](../README.md) | [Next: Lesson 10](10-handle-missing-movie-with-404.md)
