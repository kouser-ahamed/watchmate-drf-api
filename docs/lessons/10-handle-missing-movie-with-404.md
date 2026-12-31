# Lesson 10: Return 404 for a missing movie

| | |
|---|---|
| **Commit** | `a8c6595` Handle Movie.DoesNotExist with 404 response in movie_details GET |
| **Date** | 2026-12-17 |
| **Installed** | Nothing new |

## Goal

Return a clear 404 when a movie does not exist, instead of a server error.

## The idea in simple words

A client asks for movie 999. It does not exist. Who made the mistake?

- **500** says: "I, the server, am broken." That is not true here.
- **404** says: "I work well, but this thing does not exist." That is the truth.

Status codes are how an API talks to other programs. An app can show "Movie not found" for a 404. For a 500 it can only say "Something went wrong".

`try/except` is a safety net. Python tries the risky line. If it fails in the way you named, Python jumps to the `except` block instead of crashing.

## Code, line by line

### `watchlist_app/api/views.py`

```python
    if request.method == 'GET':
        try:
            movie = Movie.objects.get(pk=pk)
        except Movie.DoesNotExist:
            return Response({'error': 'Movie not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = MovieSerializer(movie)
        return Response(serializer.data)
```

| Code | Meaning |
|------|---------|
| `try:` | Try code that can fail. |
| `movie = Movie.objects.get(pk=pk)` | This raises an exception when no row matches. |
| `except Movie.DoesNotExist:` | Catch only this problem. Other errors stay visible. |
| `return Response({'error': ...}, status=...404...)` | Tell the client what is wrong, then stop here. |
| `serializer = MovieSerializer(movie)` | Runs only when the movie was found. |

## Before and after

| Request | Before | After |
|---------|--------|-------|
| `GET /movie/999/` | 500 Internal Server Error | 404 `{"error": "Movie not found"}` |

## What is still missing

Only GET is protected. `PUT` and `DELETE` for an unknown id still raise `Movie.DoesNotExist` and give 500. The same `try/except` would fix them.

## What happens, step by step

| Step | `GET /movie/1/` (exists) | `GET /movie/999/` (missing) |
|------|--------------------------|-----------------------------|
| `get(pk=pk)` | Returns the movie | Raises `Movie.DoesNotExist` |
| `except` block | Skipped | Runs |
| `return` with 404 | Skipped | Ends the function here |
| Serializer lines | Run | Never reached |
| Answer | 200 and the movie | 404 and the error message |

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `except:` with no name | Real bugs also look like "not found" | Name the exception |
| No `return` in `except` | `movie` has no value, so the next line crashes | Return the 404 |
| No `status=` in the error `Response` | The client gets 200 with an error message | Add the status |

## Remember

- 4xx means the client made a mistake. 5xx means the server failed.
- Catch a specific exception. A bare `except:` hides real bugs.

## Check yourself

Answer first. Then open the answer.

**1. Why is only `get(...)` inside `try`?**

<details>
<summary>Show the answer</summary>

It is the only line that can raise `DoesNotExist`. A small `try` block does not hide other problems.

</details>

**2. Does `Movie.objects.all()` need the same protection?**

<details>
<summary>Show the answer</summary>

No. With no rows it returns an empty QuerySet, not an error.

</details>

**3. How can you protect PUT and DELETE?**

<details>
<summary>Show the answer</summary>

Use the same `try/except` around their `get()` lines.

</details>

---

[Previous: Lesson 09](09-delete-movies.md) | [All lessons](../README.md) | [Next: Lesson 11](11-class-based-views-with-apiview.md)
