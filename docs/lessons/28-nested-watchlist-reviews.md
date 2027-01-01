# Lesson 28: Nested WatchList reviews with get_queryset and perform_create

| | |
|---|---|
| **Commit** | Scope ReviewList to a WatchList item using get_queryset and perform_create |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Move the review list/create endpoint under `/watch/list/<int:pk>/reviews/` so `GET` returns only the reviews for that `WatchList` item, and `POST` automatically attaches the review to that `WatchList` item without sending `"watchlist"` in the JSON body.

## The idea in simple words

In [Lesson 26](26-review-list-with-generics-and-mixins.md), `/watch/reviews/` returned **all** reviews from every movie mixed together, and the client had to send `"watchlist": 1` in the `POST` body.

Now the `WatchList` ID lives directly in the URL: `/watch/list/1/reviews/`.
- On `GET /watch/list/1/reviews/`, `get_queryset()` filters `Review` rows where `watchlist=1`.
- On `POST /watch/list/1/reviews/`, `perform_create()` reads `pk=1` from the URL and sets `watchlist` automatically before saving.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
class ReviewSerializer(serializers.ModelSerializer):
    review_user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Review
        exclude = ('watchlist',)
```

Because `watchlist` now comes from the URL (`<int:pk>`), we exclude it from the serializer input so the client does not have to send `"watchlist"` in the JSON body.

### `watchlist_app/api/views.py`

```python
class ReviewList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        pk = self.kwargs['pk']
        return Review.objects.filter(watchlist=pk)

    def perform_create(self, serializer):
        pk = self.kwargs.get('pk')
        watchlist = WatchList.objects.get(pk=pk)
        serializer.save(watchlist=watchlist)

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
```

| Code | Meaning |
|------|---------|
| `self.kwargs['pk']` | Reads the `<int:pk>` captured from the URL. |
| `def get_queryset(self):` | Replaces the static `queryset = Review.objects.all()` so DRF filters reviews by `watchlist=pk` on every request. |
| `def perform_create(self, serializer):` | Hook called by `CreateModelMixin.create()` right when saving. |
| `serializer.save(watchlist=watchlist)` | Passes the `WatchList` instance directly into `Review.objects.create(...)`, filling `watchlist_id`. |

### `watchlist_app/api/urls.py`

```python
    path('list/<int:pk>/reviews/', ReviewList.as_view(), name='reviews-list'),
    path('reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
```

| URL | View | Purpose |
|-----|------|---------|
| `/watch/list/<pk>/reviews/` | `ReviewList` | `GET` reviews for that `WatchList`, `POST` a new review under it |
| `/watch/reviews/<pk>/` | `ReviewDetail` | `GET` one review by its own `id` |

## Try it

`POST /watch/list/1/reviews/` with:

```json
{
  "rating": 5,
  "description": "Mind blowing!",
  "active": true
}
```

returns `201 Created`:

```json
{
  "id": 1,
  "rating": 5,
  "description": "Mind blowing!",
  "active": true,
  "created": "2027-01-01",
  "updated": "2027-01-01"
}
```

`GET /watch/list/1/reviews/` returns `1` review, while `GET /watch/list/2/reviews/` returns `0` reviews (`[]`).

## What happens, step by step

1. Client sends `POST /watch/list/1/reviews/` with `{"rating": 5, "description": "Mind blowing!", "active": true}`.
2. `ReviewList.post()` calls `self.create()`.
3. `CreateModelMixin.create()` validates the JSON with `ReviewSerializer` (which excludes `watchlist`).
4. `CreateModelMixin.create()` calls `self.perform_create(serializer)`.
5. `perform_create()` looks up `WatchList.objects.get(pk=1)` and calls `serializer.save(watchlist=watchlist)`.
6. SQLite inserts the `Review` with `watchlist_id = 1` and DRF returns `201 Created`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Putting `StreamPlatformAV.as_view()` on `stream-platforms/<int:pk>/reviews/` | `TypeError: StreamPlatformAV.get() got an unexpected keyword argument 'pk'` | Use `ReviewList.as_view()` on `list/<int:pk>/reviews/` |
| Keeping `queryset = Review.objects.all()` instead of `get_queryset()` | Every `WatchList` URL shows all reviews from all movies | Override `get_queryset(self)` |
| Excluding `'watchlist'` without overriding `perform_create()` | `IntegrityError: NOT NULL constraint failed: watchlist_app_review.watchlist_id` | Call `serializer.save(watchlist=watchlist)` in `perform_create()` |

## Remember

- Use `get_queryset(self)` whenever the queryset depends on a URL parameter like `pk`.
- Use `perform_create(self, serializer)` to attach extra model fields (like a `ForeignKey` from the URL or `request.user`) when saving.

## Check yourself

Answer first. Then open the answer.

**1. Why did we remove `queryset = Review.objects.all()` and add `get_queryset(self)`?**

<details>
<summary>Show the answer</summary>

Because `queryset` is evaluated as a static attribute, whereas `get_queryset(self)` runs per request and can read `self.kwargs['pk']` from the URL.

</details>

**2. How does `Review` get its `watchlist` if `exclude = ('watchlist',)` is set on `ReviewSerializer`?**

<details>
<summary>Show the answer</summary>

`perform_create()` fetches `WatchList.objects.get(pk=pk)` from the URL and passes it via `serializer.save(watchlist=watchlist)`.

</details>

---

[Previous: Lesson 27](27-review-detail-with-retrieve-mixin.md) | [All lessons](../README.md) | [Next: Lesson 29](29-concrete-generic-views.md)
