# Lesson 23: Nested serializers and watchlist detail URL

| | |
|---|---|
| **Commit** | Add nested WatchListSerializer to StreamPlatformSerializer and update watchlist detail URL |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Show every platform's `WatchList` items inside the `StreamPlatform` JSON response using a **nested serializer**, and move the `WatchList` detail URL under `list/<int:pk>/`.

## The idea in simple words

Before this change, `GET /watch/stream-platforms/1/` only returned Netflix's own fields (`id`, `name`, `about`, `website`). If you wanted to see which movies and shows belong to Netflix, you had to make a second request or filter them yourself.

A **nested serializer** places one serializer inside another, like putting a list of receipts inside a folder. When DRF serializes a `StreamPlatform`, it asks `WatchListSerializer` to format all of that platform's `WatchList` items and embeds them right inside the response.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
class WatchListSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = WatchList
        fields = "__all__"


# serializer for StreamPlatform model : Serializer relationship with WatchList model using nested serialization

class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist = WatchListSerializer(many=True, read_only=True)
    
    class Meta:
        model = StreamPlatform
        fields = "__all__"
```

| Code | Meaning |
|------|---------|
| Moving `WatchListSerializer` above `StreamPlatformSerializer` | Python reads a file from top to bottom. `StreamPlatformSerializer` refers to `WatchListSerializer`, so `WatchListSerializer` must be defined first. |
| `watchlist = ...` | The field name must match `related_name='watchlist'` from `WatchList.platform` (see [Lesson 21](21-related-name-on-foreign-key.md)). |
| `WatchListSerializer(...)` | Use `WatchListSerializer` to convert each related `WatchList` object into JSON. |
| `many=True` | One platform can have many watchlist items, so DRF expects a list (QuerySet) instead of a single object. |
| `read_only=True` | Include `watchlist` in `GET` responses, but do not require it when creating or updating a platform with `POST` or `PUT`. |

### `watchlist_app/api/urls.py`

```python
urlpatterns = [
    path('list/', WatchListAV.as_view(), name='watchlist_list'),
    path('list/<int:pk>/', WatchListDetailAV.as_view(), name='watchlist_details'),
    path('stream-platforms/', StreamPlatformAV.as_view(), name='stream_platforms'),
    path('stream-platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream_platform_details'),
]
```

| Old | New |
|-----|-----|
| `path('<int:pk>/', WatchListDetailAV.as_view(), ...)` | `path('list/<int:pk>/', WatchListDetailAV.as_view(), ...)` |

Now both watchlist endpoints share the `/watch/list/` prefix: `/watch/list/` for the list and `/watch/list/1/` for a single item.

## Try it

Requesting `GET /watch/stream-platforms/1/` returns `200 OK`:

```json
{
  "id": 1,
  "watchlist": [
    {
      "id": 1,
      "title": "Dark",
      "storyline": "Time travel in Winden",
      "active": true,
      "created": "2027-01-01T05:36:39.672092Z",
      "platform": 1
    },
    {
      "id": 2,
      "title": "Ozark",
      "storyline": "Money laundering in the Ozarks",
      "active": true,
      "created": "2027-01-01T05:36:39.672328Z",
      "platform": 1
    }
  ],
  "name": "Netflix",
  "about": "Streaming service",
  "website": "https://netflix.com"
}
```

Requesting `GET /watch/list/1/` returns `200 OK`:

```json
{
  "id": 1,
  "title": "Dark",
  "storyline": "Time travel in Winden",
  "active": true,
  "created": "2027-01-01T05:36:39.672092Z",
  "platform": 1
}
```

The old URL `/watch/1/` now returns `404 Not Found`.

## What happens, step by step

1. A client sends `GET /watch/stream-platforms/1/`.
2. `StreamPlatformDetailAV` fetches the `StreamPlatform` with `pk=1` (`Netflix`).
3. `StreamPlatformSerializer` runs `fields = "__all__"` plus the `watchlist` field.
4. For `watchlist`, DRF looks up `platform.watchlist.all()` using the `related_name='watchlist'` defined on `WatchList.platform`.
5. It passes those `WatchList` objects to `WatchListSerializer(many=True)`, which turns each one into a dictionary.
6. DRF combines the platform fields and the `"watchlist"` list into one JSON response.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Defining `StreamPlatformSerializer` above `WatchListSerializer` | `NameError: name 'WatchListSerializer' is not defined` | Define `WatchListSerializer` first |
| Field name does not match `related_name` (e.g. `watchlists = ...`) | `AttributeError: Got AttributeError when attempting to get a value for field 'watchlists' on serializer 'StreamPlatformSerializer'` | Match the `related_name` (`watchlist`) |
| Forgetting `many=True` | `AttributeError` when DRF tries to read `title` on a manager/QuerySet | Pass `many=True` |
| Forgetting `read_only=True` | `POST /watch/stream-platforms/` fails asking for `watchlist` | Pass `read_only=True` |

## Remember

- A nested serializer's attribute name on the parent serializer must match the `related_name` of the `ForeignKey`.
- Always pass `many=True` for a one-to-many relationship, and `read_only=True` when the nested items should not be required on `POST`/`PUT`.
- The watchlist detail endpoint is now `/watch/list/<int:pk>/`.

## Check yourself

Answer first. Then open the answer.

**1. Why did `WatchListSerializer` have to move above `StreamPlatformSerializer`?**

<details>
<summary>Show the answer</summary>

Because `StreamPlatformSerializer` references `WatchListSerializer` when its class body runs, and Python executes the file from top to bottom.

</details>

**2. Why is `many=True` needed on `watchlist = WatchListSerializer(many=True, read_only=True)`?**

<details>
<summary>Show the answer</summary>

Because one `StreamPlatform` can have many `WatchList` items, so `platform.watchlist.all()` returns multiple objects rather than a single one.

</details>

**3. What URL now fetches the `WatchList` item with `id=1`?**

<details>
<summary>Show the answer</summary>

`/watch/list/1/`

</details>

---

[Previous: Lesson 22](22-revision-notes-and-agent-rules.md) | [All lessons](../README.md) | [Next: Lesson 24](24-serializer-relations.md)
