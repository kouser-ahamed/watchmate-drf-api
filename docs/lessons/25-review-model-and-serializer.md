# Lesson 25: Review model, migration, and nested ReviewSerializer

| | |
|---|---|
| **Commit** | Add Review model, migration, admin registration, and nested ReviewSerializer |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Add a `Review` model so each `WatchList` item can have many user ratings and descriptions, generate its migration, register it in the admin, and nest `ReviewSerializer` inside `WatchListSerializer`.

## The idea in simple words

Right now, `StreamPlatform` has many `WatchList` items, and each `WatchList` item has a title and storyline. Users also want to leave ratings (1 to 5) and short comments on a movie or show.

Just like `WatchList` points to `StreamPlatform` with a `ForeignKey`, `Review` points to `WatchList`:

```text
StreamPlatform (1) ---> (many) WatchList (1) ---> (many) Review
```

## Commands

```bash
python manage.py makemigrations
python manage.py migrate
```

`makemigrations` created `watchlist_app/migrations/0003_alter_watchlist_platform_review.py` and `migrate` created the `watchlist_app_review` table in SQLite.

## Code, line by line

### `watchlist_app/models.py`

```python
from django.core.validators import MinValueValidator, MaxValueValidator
```

```python
class Review(models.Model):
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    watchlist = models.ForeignKey(WatchList, on_delete=models.CASCADE, related_name='reviews')
    description = models.CharField(max_length=200, null=True)
    active= models.BooleanField(default=True)
    created = models.DateField(auto_now_add=True)
    updated = models.DateField(auto_now=True)
    
    def __str__(self):
        return str(self.rating) + " | " + self.watchlist.title
```

| Code | Meaning |
|------|---------|
| `MinValueValidator(1), MaxValueValidator(5)` | Built-in Django validators that reject any rating below `1` or above `5`. |
| `PositiveIntegerField(...)` | Stores an integer that cannot be negative. |
| `ForeignKey(WatchList, ..., related_name='reviews')` | Links each review to one `WatchList` item. `watchlist.reviews.all()` returns all reviews for that item. |
| `null=True` | Allows `description` to be `NULL` in the database when no text is provided. |
| `created = models.DateField(auto_now_add=True)` | Saves the date once when the review is created. |
| `updated = models.DateField(auto_now=True)` | Updates the date automatically every time the review is saved. |
| `str(self.rating) + " \| " + self.watchlist.title` | Converts the integer `rating` to a string so `__str__` returns `"5 \| Dark"`. |

### `watchlist_app/migrations/0003_alter_watchlist_platform_review.py`

This migration does two things:
1. Records `related_name='watchlist'` on `WatchList.platform` from [Lesson 21](21-related-name-on-foreign-key.md).
2. Creates the `Review` table with `id`, `rating`, `description`, `active`, `created`, `updated`, and `watchlist`.

### `watchlist_app/admin.py`

```python
from watchlist_app.models import StreamPlatform, WatchList, Review
# Register your models here.
admin.site.register(WatchList)
admin.site.register(StreamPlatform)
admin.site.register(Review)
```

Registers `Review` so you can add and view reviews in `/admin/`.

### `watchlist_app/api/serializers.py`

```python
class ReviewSerializer(serializers.ModelSerializer):
    review_user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Review
        exclude = ('watchlist',)
```

```python
class WatchListSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = WatchList
        fields = "__all__"
```

| Code | Meaning |
|------|---------|
| `exclude = ('watchlist',)` | Include all `Review` fields except `watchlist`. The trailing comma makes `('watchlist',)` a 1-item tuple instead of a plain string. |
| `reviews = ReviewSerializer(many=True, read_only=True)` | Nests all related reviews inside `WatchListSerializer` using `related_name='reviews'`. |
| `review_user = serializers.StringRelatedField(read_only=True)` | Prepared for a future `review_user` field on `Review`. Because `Review` does not have `review_user` yet, DRF does not output it yet. |

## Try it

With one `Review(rating=5, description='Mind-bending series')` on `Dark`, `GET /watch/list/1/` returns `200 OK`:

```json
{
  "id": 1,
  "reviews": [
    {
      "id": 1,
      "rating": 5,
      "description": "Mind-bending series",
      "active": true,
      "created": "2027-01-01",
      "updated": "2027-01-01"
    }
  ],
  "title": "Dark",
  "storyline": "Time travel in Winden",
  "active": true,
  "created": "2027-01-01T13:52:44.978272Z",
  "platform": 1
}
```

## What happens, step by step

1. A client sends `GET /watch/list/1/`.
2. `WatchListDetailAV` fetches `WatchList(pk=1)` (`Dark`).
3. `WatchListSerializer` reads `dark.reviews.all()` via `related_name='reviews'`.
4. `ReviewSerializer(many=True)` formats each `Review` without repeating `watchlist` (because of `exclude = ('watchlist',)`).
5. The JSON response includes `"reviews": [...]` inside `Dark`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Writing `Auto_now_add=True` with a capital `A` | `TypeError: Field.__init__() got an unexpected keyword argument 'Auto_now_add'` | Use lowercase `auto_now_add=True` |
| Returning `self.rating` in `__str__` | `TypeError: __str__ returned non-string (type int)` | Use `str(self.rating)` |
| Writing `exclude = ('watchlist')` without a comma | `TypeError` because Python treats it as a string, not a tuple | Add the trailing comma: `('watchlist',)` |

## Remember

- `auto_now_add=True` is set once on creation; `auto_now=True` updates on every save.
- `__str__` must always return a string (`str`), never an `int`.
- Views and URLs for creating/updating/deleting `Review` items are not added yet; reviews can currently be created in Django admin and read through `WatchListSerializer`.

## Check yourself

Answer first. Then open the answer.

**1. Why is the comma needed in `exclude = ('watchlist',)`?**

<details>
<summary>Show the answer</summary>

Without the trailing comma, Python treats `('watchlist')` as a plain string in parentheses instead of a 1-item tuple.

</details>

**2. What is the difference between `auto_now_add=True` and `auto_now=True`?**

<details>
<summary>Show the answer</summary>

`auto_now_add=True` sets the date once when the row is first created. `auto_now=True` updates the date every time the row is saved.

</details>

**3. Why did `Auto_now_add=True` raise a `TypeError`?**

<details>
<summary>Show the answer</summary>

Python keyword arguments are case-sensitive, so Django only recognizes lowercase `auto_now_add`.

</details>

---

[Previous: Lesson 24](24-serializer-relations.md) | [All lessons](../README.md) | [Next: Lesson 26](26-review-list-with-generics-and-mixins.md)
