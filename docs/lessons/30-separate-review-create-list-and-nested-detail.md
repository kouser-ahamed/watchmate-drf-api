# Lesson 30: Separate `ReviewCreate`, `ReviewList`, and nested `ReviewDetail`

| | |
|---|---|
| **Commit** | Separate ReviewCreate and ReviewList, and scope ReviewDetail under WatchList |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Split `ReviewList` into two dedicated views (`ReviewCreate` using `CreateAPIView` and `ReviewList` using `ListAPIView`), and nest `ReviewDetail` under `/watch/list/<watchlist_pk>/reviews/<pk>/` so it only returns reviews belonging to that `WatchList` item.

## The idea in simple words

Sometimes you want separate URLs for creating vs. listing (for example, to attach different permissions later: anyone can read reviews, only logged-in users can create one).

Also, when `ReviewDetail` lives under a movie (`/watch/list/4/reviews/3/`), you want two guarantees:
1. Django does not allow `<int:pk>` twice in the same URL, so the first one is named `<int:watchlist_pk>`.
2. `ReviewDetail` filters by `watchlist=watchlist_pk`, so `/watch/list/4/reviews/3/` only succeeds if review `3` actually belongs to `WatchList` `4`.

## Code, line by line

### `watchlist_app/api/views.py`

```python
class ReviewCreate(generics.CreateAPIView):
    serializer_class = ReviewSerializer

    def perform_create(self, serializer):
        pk = self.kwargs.get('pk')
        watchlist = WatchList.objects.get(pk=pk)
        serializer.save(watchlist=watchlist)


class ReviewList(generics.ListAPIView):
    serializer_class = ReviewSerializer
    
    def get_queryset(self):
        pk = self.kwargs['pk']
        return Review.objects.filter(watchlist=pk)
    
class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        watchlist_pk = self.kwargs['watchlist_pk']
        return Review.objects.filter(watchlist=watchlist_pk)
```

| Code | Meaning |
|------|---------|
| `generics.CreateAPIView` | Handles `POST` only (returns `405 Method Not Allowed` on `GET`). |
| `generics.ListAPIView` | Handles `GET` (list) only (returns `405 Method Not Allowed` on `POST`). |
| `ReviewCreate.perform_create` | Reads `pk` from the URL, looks up the `WatchList`, and saves the new `Review` with `watchlist=watchlist`. |
| `ReviewList.get_queryset` | Returns only reviews where `watchlist=pk`. |
| `ReviewDetail.get_queryset` | Filters by `watchlist=watchlist_pk` before `RetrieveUpdateDestroyAPIView` looks up `pk`. |

### `watchlist_app/api/urls.py`

```python
from watchlist_app.api.views import ReviewDetail, ReviewList, StreamPlatformAV, StreamPlatformDetailAV, WatchListAV, WatchListDetailAV, ReviewCreate
```

```python
    path('list/<int:pk>/reviews-create/', ReviewCreate.as_view(), name='review-create'),
    path('list/<int:pk>/reviews/', ReviewList.as_view(), name='reviews-list'),
    path('list/<int:watchlist_pk>/reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
```

| URL | View | Methods |
|-----|------|---------|
| `/watch/list/<pk>/reviews-create/` | `ReviewCreate` | `POST` |
| `/watch/list/<pk>/reviews/` | `ReviewList` | `GET` |
| `/watch/list/<watchlist_pk>/reviews/<pk>/` | `ReviewDetail` | `GET`, `PUT`, `PATCH`, `DELETE` |

## Try it

- `POST /watch/list/1/reviews-create/` with `{"rating": 5, "description": "Great!", "active": true}` → `201 Created`
- `GET /watch/list/1/reviews/` → `200 OK`
- `GET /watch/list/1/reviews/1/` → `200 OK`
- `GET /watch/list/2/reviews/1/` (when review `1` belongs to `WatchList` `1`, not `2`) → `404 Not Found`

## What happens, step by step

1. Client sends `GET /watch/list/1/reviews/1/`.
2. Django extracts `watchlist_pk=1` and `pk=1` and routes to `ReviewDetail`.
3. `ReviewDetail.get_queryset()` narrows the search to `Review.objects.filter(watchlist=1)`.
4. `RetrieveUpdateDestroyAPIView` looks up `pk=1` inside that filtered queryset.
5. If review `1` belongs to `WatchList` `1`, it returns `200 OK`; if it belongs to another `WatchList`, it returns `404 Not Found`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Writing `list/<int:pk>/reviews/<int:pk>/` | `PatternError: redefinition of group name 'pk' as group 2; was group 1` | Name the first parameter `<int:watchlist_pk>` |
| Reusing `name='reviews-list'` on `reviews-create/` | URL reversing ambiguity | Use a unique name: `name='review-create'` |

## Remember

- A single URL pattern cannot have two parameters with the same name (`pk`).
- `CreateAPIView` (`POST` only) and `ListAPIView` (`GET` only) let you separate creation and listing onto their own URLs.

## Check yourself

Answer first. Then open the answer.

**1. Why did `list/<int:pk>/reviews/<int:pk>/` raise `PatternError`?**

<details>
<summary>Show the answer</summary>

Because Python regular expressions do not allow two capture groups with the same name (`pk`) in one URL pattern.

</details>

**2. What happens when you request `/watch/list/2/reviews/1/` if review `1` belongs to `WatchList` `1`?**

<details>
<summary>Show the answer</summary>

`ReviewDetail.get_queryset()` filters to `watchlist=2`, so `pk=1` is not found and DRF returns `404 Not Found`.

</details>

---

[Previous: Lesson 29](29-concrete-generic-views.md) | [All lessons](../README.md) | [Next: Lesson 31](31-resource-based-api-urls.md)
