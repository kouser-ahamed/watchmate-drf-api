# Lesson 31: Resource-based API URLs under `api/`

| | |
|---|---|
| **Commit** | Standardize API URLs under api/ with resource-based names |
| **Date** | 2027-01-02 |
| **Installed** | Nothing new |

## Goal

Replace generic, mixed URL paths (`/watch/list/`, `/watch/stream-platforms/`, `/watch/list/1/reviews-create/`) with clear, resource-based RESTful paths under `/api/` and consistent `name=` conventions.

## The idea in simple words

Earlier, `/watch/list/` didn't tell you **what** was in the list (movies, platforms, or reviews), and the `name=` values mixed underscores (`watchlist_list`, `stream_platforms`) with hyphens (`review-create`, `review-detail`).

Using resource nouns (`watchlist/`, `platforms/`, `reviews/`) under `api/` makes every URL self-explanatory:

| Old URL | New URL | Why it's clearer |
|---|---|---|
| `/watch/list/` | `/api/watchlist/` | Clearly returns WatchList items |
| `/watch/list/<pk>/` | `/api/watchlist/<pk>/` | Clearly one WatchList item |
| `/watch/stream-platforms/` | `/api/platforms/` | Shorter, clean resource name |
| `/watch/stream-platforms/<pk>/` | `/api/platforms/<pk>/` | Clearly one StreamPlatform |
| `/watch/list/<pk>/reviews-create/` | `/api/watchlist/<pk>/review-create/` | Consistent singular action |
| `/watch/list/<pk>/reviews/` | `/api/watchlist/<pk>/reviews/` | Clearly reviews of that WatchList |
| `/watch/list/<watchlist_pk>/reviews/<pk>/` | `/api/watchlist/<watchlist_pk>/reviews/<pk>/` | Clearly one review under that WatchList |

## Code, line by line

### `watchmate/urls.py`

```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('watchlist_app.api.urls')),
]
```

Moves all API endpoints under `/api/`.

### `watchlist_app/api/urls.py`

```python
urlpatterns = [
    path('watchlist/', WatchListAV.as_view(), name='watchlist-list'),
    path('watchlist/<int:pk>/', WatchListDetailAV.as_view(), name='watchlist-detail'),
    path('platforms/', StreamPlatformAV.as_view(), name='stream-list'),
    path('platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream-detail'),
    path('watchlist/<int:pk>/review-create/', ReviewCreate.as_view(), name='review-create'),
    path('watchlist/<int:pk>/reviews/', ReviewList.as_view(), name='review-list'),
    path('watchlist/<int:watchlist_pk>/reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
]
```

Every `name=` now follows the same `resource-action` pattern with hyphens (`watchlist-list`, `watchlist-detail`, `stream-list`, `stream-detail`, `review-create`, `review-list`, `review-detail`).

## Try it

All 7 endpoints tested against an in-memory SQLite database:
- `GET /api/watchlist/` → `200 OK`
- `GET /api/watchlist/1/` → `200 OK`
- `GET /api/platforms/` → `200 OK`
- `GET /api/platforms/1/` → `200 OK`
- `POST /api/watchlist/1/review-create/` → `201 Created`
- `GET /api/watchlist/1/reviews/` → `200 OK`
- `GET /api/watchlist/1/reviews/1/` → `200 OK`

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Requesting old `/watch/...` URLs after changing the prefix to `api/` | `404 Not Found` | Use `/api/...` instead of `/watch/...` |
| Mixing underscores and hyphens in `name=` | Harder to remember when calling `reverse(...)` | Pick one style (hyphens) everywhere |

## Remember

- Name API routes after **resources** (nouns like `watchlist/`, `platforms/`, `reviews/`), not generic verbs or words like `list/`.
- Keep `name=` consistent across the whole app.

## Check yourself

Answer first. Then open the answer.

**1. Why is `/api/watchlist/` better than `/watch/list/`?**

<details>
<summary>Show the answer</summary>

Because `watchlist/` immediately tells you which resource the endpoint returns, instead of a vague `list/`.

</details>

**2. What prefix do all API endpoints now start with?**

<details>
<summary>Show the answer</summary>

`/api/` (configured in `watchmate/urls.py`).

</details>

---

[Previous: Lesson 30](30-separate-review-create-list-and-nested-detail.md) | [All lessons](../README.md)
