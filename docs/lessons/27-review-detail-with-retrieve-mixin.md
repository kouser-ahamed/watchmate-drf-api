# Lesson 27: Review detail with RetrieveModelMixin

| | |
|---|---|
| **Commit** | Add ReviewDetail view with RetrieveModelMixin and review-detail URL |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Add a `GET` endpoint at `/watch/reviews/<int:pk>/` to fetch a single `Review` by its `id` using DRF's **`RetrieveModelMixin`** and **`GenericAPIView`**.

## The idea in simple words

In [Lesson 26](26-review-list-with-generics-and-mixins.md), `ReviewList` handled `/watch/reviews/` (`GET` all, `POST` create). To read one specific review, you need a detail view that takes `<int:pk>`.

With `APIView` (like `WatchListDetailAV`), you had to write `try / Review.objects.get(pk=pk) / except Review.DoesNotExist` yourself. `RetrieveModelMixin` already does that lookup and returns `404 Not Found` automatically if the `pk` does not exist.

## Code, line by line

### `watchlist_app/api/views.py`

```python
class ReviewDetail(mixins.RetrieveModelMixin, generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
```

| Code | Meaning |
|------|---------|
| `mixins.RetrieveModelMixin` | Adds `self.retrieve()` to fetch one object by `pk` and return `200 OK` (or `404 Not Found` if missing). |
| `generics.GenericAPIView` | Reads `queryset`, `serializer_class`, and the URL's `pk` kwarg. |
| `def get(...)` -> `self.retrieve(...)` | Connects HTTP `GET` to `RetrieveModelMixin`. |

### `watchlist_app/api/urls.py`

```python
from watchlist_app.api.views import ReviewDetail, ReviewList, StreamPlatformAV, StreamPlatformDetailAV, WatchListAV, WatchListDetailAV
```

```python
    path('reviews/', ReviewList.as_view(), name='reviews-list'),
    path('reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
```

| Code | Meaning |
|------|---------|
| `'reviews/<int:pk>/'` | Matches `/watch/reviews/1/`, `/watch/reviews/2/`, etc., and passes `pk` to `ReviewDetail`. |
| `name='review-detail'` | Unique URL name for this endpoint. |

## Try it

`GET /watch/reviews/1/` returns `200 OK`:

```json
{
  "id": 1,
  "rating": 5,
  "description": "Amazing!",
  "active": true,
  "created": "2027-01-01",
  "updated": "2027-01-01",
  "watchlist": 1
}
```

`GET /watch/reviews/999/` (when no review has `id=999`) returns `404 Not Found`:

```json
{
  "detail": "No Review matches the given query."
}
```

## What happens, step by step

1. Client sends `GET /watch/reviews/1/`.
2. Django routes it to `ReviewDetail.get()` with `pk=1`.
3. `self.retrieve()` calls `GenericAPIView.get_object()`, which filters `Review.objects.all()` by `pk=1`.
4. If found, `ReviewSerializer` serializes the object and returns `200 OK`.
5. If not found, DRF catches `Http404` and returns `404 Not Found` with `"No Review matches the given query."`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Writing `generics.RetrieveModelMixin` instead of `mixins.RetrieveModelMixin` | `AttributeError: module 'rest_framework.generics' has no attribute 'RetrieveModelMixin'` | Import/use `mixins.RetrieveModelMixin` |
| Forgetting `<int:pk>/` in `urls.py` | `AssertionError: Expected view ReviewDetail to be called with a URL keyword argument named "pk"` | Add `<int:pk>/` to the URL pattern |

## Remember

- All DRF mixins (`ListModelMixin`, `CreateModelMixin`, `RetrieveModelMixin`, `UpdateModelMixin`, `DestroyModelMixin`) live in `rest_framework.mixins`, not `rest_framework.generics`.
- `ReviewDetail` currently handles `GET` only; `UpdateModelMixin` (`PUT`/`PATCH`) and `DestroyModelMixin` (`DELETE`) can be added later.

## Check yourself

Answer first. Then open the answer.

**1. Where does `RetrieveModelMixin` live in DRF?**

<details>
<summary>Show the answer</summary>

In `rest_framework.mixins` (`mixins.RetrieveModelMixin`), not `rest_framework.generics`.

</details>

**2. What does `self.retrieve()` return if `pk=999` does not exist?**

<details>
<summary>Show the answer</summary>

`404 Not Found` with `{"detail": "No Review matches the given query."}`.

</details>

---

[Previous: Lesson 26](26-review-list-with-generics-and-mixins.md) | [All lessons](../README.md) | [Next: Lesson 28](28-nested-watchlist-reviews.md)
