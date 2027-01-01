# Lesson 26: Review list and create with mixins and GenericAPIView

| | |
|---|---|
| **Commit** | Add ReviewList view with mixins and GenericAPIView, reviews URL, and include watchlist in ReviewSerializer |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Add `GET` (list all reviews) and `POST` (create a review) at `/watch/reviews/` using DRF's **mixins** and **`GenericAPIView`**, instead of writing the `APIView` boilerplate by hand.

## The idea in simple words

In `WatchListAV` and `StreamPlatformAV`, you wrote the exact same code twice:
- On `GET`: fetch `.objects.all()`, call `Serializer(items, many=True)`, return `Response(serializer.data)`.
- On `POST`: call `Serializer(data=request.data)`, check `is_valid()`, `.save()`, return `201` or `400`.

DRF **mixins** already contain that code:
- `ListModelMixin` has `.list()` for `GET`.
- `CreateModelMixin` has `.create()` for `POST`.

`GenericAPIView` provides the shared `queryset` and `serializer_class` attributes that those mixins need. You just wire `get()` to `self.list(...)` and `post()` to `self.create(...)`.

## Code, line by line

### `watchlist_app/api/views.py`

```python
from rest_framework import generics
from rest_framework import mixins
from watchlist_app.models import WatchList, StreamPlatform, Review
from watchlist_app.api.serializers import ReviewSerializer, StreamPlatformSerializer, WatchListSerializer


class ReviewList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
```

| Code | Meaning |
|------|---------|
| `mixins.ListModelMixin` | Adds `self.list()` to serialize `queryset` and return `200 OK`. |
| `mixins.CreateModelMixin` | Adds `self.create()` to validate, save, and return `201 Created` (or `400` on error). |
| `generics.GenericAPIView` | Base class that reads `queryset` and `serializer_class`. Always list it after the mixins. |
| `queryset = Review.objects.all()` | The database rows `ReviewList` works with. |
| `serializer_class = ReviewSerializer` | The serializer used for both `GET` and `POST`. |
| `def get(...)` -> `self.list(...)` | Connects HTTP `GET` to `ListModelMixin`. |
| `def post(...)` -> `self.create(...)` | Connects HTTP `POST` to `CreateModelMixin`. |

### `watchlist_app/api/urls.py`

```python
from watchlist_app.api.views import ReviewList, StreamPlatformAV, StreamPlatformDetailAV, WatchListAV, WatchListDetailAV

urlpatterns = [
    path('list/', WatchListAV.as_view(), name='watchlist_list'),
    path('list/<int:pk>/', WatchListDetailAV.as_view(), name='watchlist_details'),
    path('stream-platforms/', StreamPlatformAV.as_view(), name='stream_platforms'),
    path('stream-platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream_platform_details'),
    path('reviews/', ReviewList.as_view(), name='reviews-list'),
]
```

Maps `/watch/reviews/` to `ReviewList`.

### `watchlist_app/api/serializers.py`

```python
class ReviewSerializer(serializers.ModelSerializer):
    review_user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Review
        fields = "__all__"
        
        # exclude = ('watchlist',)
```

Switching from `exclude = ('watchlist',)` to `fields = "__all__"` allows the client to send `"watchlist": 1` in `POST /watch/reviews/` so a review can be created for any `WatchList` item.

## Try it

`POST /watch/reviews/` with:

```json
{
  "watchlist": 1,
  "rating": 5,
  "description": "Amazing!",
  "active": true
}
```

returns `201 Created`:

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

`GET /watch/reviews/` returns `200 OK`:

```json
[
  {
    "id": 1,
    "rating": 5,
    "description": "Amazing!",
    "active": true,
    "created": "2027-01-01",
    "updated": "2027-01-01",
    "watchlist": 1
  }
]
```

## What happens, step by step

1. Client sends `POST /watch/reviews/` with `{"watchlist": 1, "rating": 5, ...}`.
2. Django routes `/watch/reviews/` to `ReviewList.post()`.
3. `ReviewList.post()` calls `self.create()`, from `CreateModelMixin`.
4. `CreateModelMixin` creates `ReviewSerializer(data=request.data)`, runs `is_valid()`, and calls `serializer.save()`.
5. Because `fields = "__all__"` includes `watchlist`, `validated_data` contains `watchlist`, and SQLite saves the new `Review` row and returns `201 Created`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Requesting `/watch/review` instead of `/watch/reviews/` | `404 Not Found` | Match the exact path in `urls.py`: `/watch/reviews/` |
| Keeping `exclude = ('watchlist',)` while posting to `/watch/reviews/` | `IntegrityError: NOT NULL constraint failed: watchlist_app_review.watchlist_id` | Use `fields = "__all__"` so `watchlist` is accepted in `POST` |
| Leaving unused auto-imports (`from asyncio import mixins`, `from unittest.mock import patch`) | Confusing imports at the top of the file | Remove unused imports if your editor adds them by mistake |

## Remember

- `ListModelMixin` + `CreateModelMixin` + `GenericAPIView` give you list and create without writing `Serializer(...)` or `is_valid()` yourself.
- A detail view for single-review `GET`, `PUT`/`PATCH`, and `DELETE` is not added yet.

## Check yourself

Answer first. Then open the answer.

**1. Which two mixins handle `GET` (list) and `POST` (create)?**

<details>
<summary>Show the answer</summary>

`ListModelMixin` (via `self.list()`) and `CreateModelMixin` (via `self.create()`).

</details>

**2. Why did `exclude = ('watchlist',)` cause an `IntegrityError` on `POST /watch/reviews/`?**

<details>
<summary>Show the answer</summary>

Because DRF ignored the `"watchlist"` field in the JSON body, so `watchlist_id` was `NULL` when inserting into SQLite.

</details>

**3. What two class attributes does `GenericAPIView` need here?**

<details>
<summary>Show the answer</summary>

`queryset` and `serializer_class`.

</details>

---

[Previous: Lesson 25](25-review-model-and-serializer.md) | [All lessons](../README.md) | [Next: Lesson 27](27-review-detail-with-retrieve-mixin.md)
