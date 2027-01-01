# Lesson 29: Concrete generic views (`ListCreateAPIView` and `RetrieveUpdateDestroyAPIView`)

| | |
|---|---|
| **Commit** | Replace mixin-based ReviewList and ReviewDetail with concrete generic views |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Shrink `ReviewList` and `ReviewDetail` down to two lines each using DRF's **concrete generic views** (`ListCreateAPIView` and `RetrieveUpdateDestroyAPIView`).

## The idea in simple words

In [Lesson 26](26-review-list-with-generics-and-mixins.md) and [Lesson 27](27-review-detail-with-retrieve-mixin.md), you inherited from mixins and `GenericAPIView`, and still had to write `def get()`, `def post()` to call `self.list()`, `self.create()`, `self.retrieve()`.

DRF provides **concrete generic views** that already combine those mixins with `GenericAPIView` and define `get`, `post`, `put`, `patch`, and `delete` for you.

| Old (mixins + `GenericAPIView`) | New (concrete generic view) | Methods supported |
|---|---|---|
| `ListModelMixin` + `CreateModelMixin` + `GenericAPIView` | `generics.ListCreateAPIView` | `GET` (list), `POST` (create) |
| `RetrieveModelMixin` (+ update/destroy) + `GenericAPIView` | `generics.RetrieveUpdateDestroyAPIView` | `GET` (one), `PUT`, `PATCH`, `DELETE` |

## Code, line by line

### `watchlist_app/api/views.py`

```python
class ReviewList(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer   
```

| Code | Meaning |
|------|---------|
| `generics.ListCreateAPIView` | Gives `GET` (list) and `POST` (create) without writing `get()` or `post()`. |
| `generics.RetrieveUpdateDestroyAPIView` | Gives `GET` (single review), `PUT`/`PATCH` (update), and `DELETE` (delete) without writing any method handlers. |
| `queryset = Review.objects.all()` | The queryset these views operate on. |
| `serializer_class = ReviewSerializer` | The serializer used for input and output. |

The older mixin-based `ReviewList` and `ReviewDetail` classes are commented out below them for reference.

## What happens, step by step

1. Client sends `PUT /watch/reviews/1/` or `DELETE /watch/reviews/1/`.
2. `RetrieveUpdateDestroyAPIView` already has `put()`, `patch()`, and `delete()` methods inherited from `UpdateModelMixin` and `DestroyModelMixin`.
3. It fetches `Review(pk=1)` from `queryset`, validates with `ReviewSerializer` on `PUT`/`PATCH` (or deletes on `DELETE`), and returns `200 OK` (or `204 No Content`).

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Using `queryset = Review.objects.all()` on a nested URL like `list/<int:pk>/reviews/` | Every `WatchList` ID returns the exact same list of all reviews, and `POST` fails with `IntegrityError` when `watchlist` is excluded | Override `get_queryset()` and `perform_create()` on `ListCreateAPIView` |

## Remember

- Concrete generic views (`ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`) are the shortest way to write standard CRUD endpoints in DRF.
- **Note on this commit:** `ReviewList` uses `queryset = Review.objects.all()`, so `/watch/list/<pk>/reviews/` returns all reviews regardless of `pk`, and `POST` requires `get_queryset()` + `perform_create()` to filter and attach `watchlist`.

## Check yourself

Answer first. Then open the answer.

**1. Which concrete generic view handles `GET` (one), `PUT`, `PATCH`, and `DELETE`?**

<details>
<summary>Show the answer</summary>

`generics.RetrieveUpdateDestroyAPIView`

</details>

**2. Why don't `ReviewList` and `ReviewDetail` need `def get(...)` or `def post(...)` any more?**

<details>
<summary>Show the answer</summary>

Because `ListCreateAPIView` and `RetrieveUpdateDestroyAPIView` already define those HTTP method handlers for you.

</details>

---

[Previous: Lesson 28](28-nested-watchlist-reviews.md) | [All lessons](../README.md) | [Next: Lesson 30](30-separate-review-create-list-and-nested-detail.md)
