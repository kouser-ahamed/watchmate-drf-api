# Lesson 20: Change the URL prefix to watch/

| | |
|---|---|
| **Commit** | `1b2d03f` Change watchlist URL prefix to watch/ |
| **Date** | 2026-12-23 |
| **Installed** | Nothing new |

## Goal

Make the URLs shorter. `/watchlist/list/` becomes `/watch/list/`.

## The idea in simple words

A URL is like a postal address: the city first, then the street.

- `watchmate/urls.py` knows the city: `watch/`.
- `watchlist_app/api/urls.py` knows the streets: `list/`, `<int:pk>/` and so on.

If the city changes its name, the streets keep theirs. That is why one changed line is enough.

## Code, line by line

### `watchmate/urls.py`

```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('watch/', include('watchlist_app.api.urls')),
]
```

| Code | Meaning |
|------|---------|
| `path('watch/', ...)` | The new prefix. |
| `include('watchlist_app.api.urls')` | Not changed. It is the Python path of a file, not a URL. |

## The URLs now

| Old | New |
|-----|-----|
| `/watchlist/list/` | `/watch/list/` |
| `/watchlist/1/` | `/watch/1/` |
| `/watchlist/stream-platforms/` | `/watch/stream-platforms/` |
| `/watchlist/stream-platforms/1/` | `/watch/stream-platforms/1/` |

## What happens, step by step

Request: `GET /watch/stream-platforms/1/`

```text
full path                          watch/stream-platforms/1/
watchmate/urls.py removes watch/   stream-platforms/1/
api/urls.py matches                stream-platforms/<int:pk>/   with pk = 1
view                               StreamPlatformDetailAV.get(request, pk=1)
```

The app never sees the word `watch`. It works with any prefix.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| You also change the text in `include(...)` | `ModuleNotFoundError` | It is a file path. Leave it |
| `'/watch/'` with a `/` at the start | The URL does not match, and Django shows a warning | Write `'watch/'` |
| Old URLs in Postman or in a bookmark | 404 | Use the new prefix |

## Remember

- One line changed four URLs. This is the benefit of `include()`.
- The old URLs now give 404. In a real product, this would break the clients that use them.

## Check yourself

Answer first. Then open the answer.

**1. Why did `watchlist_app/api/urls.py` not change?**

<details>
<summary>Show the answer</summary>

It holds only the part after the prefix.

</details>

**2. How can you change a prefix without breaking old clients?**

<details>
<summary>Show the answer</summary>

Keep both lines for some time, one for each prefix.

</details>

---

[Previous: Lesson 19](19-stream-platform-detail-view.md) | [All lessons](../README.md) | [Next: Lesson 21](21-related-name-on-foreign-key.md)
