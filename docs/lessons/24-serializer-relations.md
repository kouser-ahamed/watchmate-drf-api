# Lesson 24: Serializer relations

| | |
|---|---|
| **Commit** | Add serializer relation examples and request context to StreamPlatform views |
| **Date** | 2027-01-01 |
| **Installed** | Nothing new |

## Goal

Explore DRF's three built-in **serializer relation** fields (`StringRelatedField`, `PrimaryKeyRelatedField`, and `HyperlinkedRelatedField`) as lighter alternatives to a full nested serializer.

## The idea in simple words

In [Lesson 23](23-nested-serializers.md), `WatchListSerializer` embedded every field of every movie inside each `StreamPlatform`. That is great when you need all the details, but sometimes you only want a list of titles, IDs, or clickable links.

DRF gives you three shortcuts:

- `StringRelatedField`: shows only the model's `__str__` text (`"Dark"`).
- `PrimaryKeyRelatedField`: shows only the database ID (`1`).
- `HyperlinkedRelatedField`: shows the full API URL to that item (`"http://127.0.0.1:8000/watch/list/1/"`).

In this commit, `WatchListSerializer` stays active for `StreamPlatformSerializer`, and the three relation fields are kept as commented examples alongside `context={'request': request}` in the views.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist = WatchListSerializer(many=True, read_only=True)
    
    # Serializer relation
    # watchlist = serializers.StringRelatedField(many=True)
    
    
    # primary key relation
    #watchlist = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    
    
    # hyperlinked relation
    #watchlist = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='watchlist_details')
```

| Code | Meaning |
|------|---------|
| `StringRelatedField(many=True)` | Calls `__str__()` on each `WatchList` object and returns a list of strings. It is read-only by default. |
| `PrimaryKeyRelatedField(many=True, read_only=True)` | Returns a list of primary key IDs (`[1, 2]`). |
| `HyperlinkedRelatedField(many=True, read_only=True, view_name='watchlist_details')` | Builds a full URL for each item using the URL pattern named `'watchlist_details'` in `urls.py`. |

### `watchlist_app/api/views.py`

```python
class StreamPlatformAV(APIView):
    
    def get(self, request):
        platform = StreamPlatform.objects.all()
        # serializer = StreamPlatformSerializer(platform, many=True, context={'request': request})
        serializer = StreamPlatformSerializer(platform, many=True)
        return Response(serializer.data)
```

```python
class StreamPlatformDetailAV(APIView):
    
    def get(self, request, pk):
        try:
            platform = StreamPlatform.objects.get(pk=pk)
        except StreamPlatform.DoesNotExist:
            return Response({'error': 'StreamPlatform not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = StreamPlatformSerializer(platform, context={'request': request})
        return Response(serializer.data)
```

| Code | Meaning |
|------|---------|
| `context={'request': request}` | Passes the current HTTP request into the serializer. `HyperlinkedRelatedField` needs `request` to build full URLs with the scheme and host (such as `http://127.0.0.1:8000`). |

## Try it

With `HyperlinkedRelatedField` enabled and `context={'request': request}` passed, `GET /watch/stream-platforms/1/` returns `200 OK`:

```json
{
  "id": 1,
  "watchlist": [
    "http://testserver/watch/list/1/",
    "http://testserver/watch/list/2/"
  ],
  "name": "Netflix",
  "about": "Streaming service",
  "website": "https://netflix.com"
}
```

## What happens, step by step

When `HyperlinkedRelatedField` runs on `StreamPlatform(pk=1)`:

1. DRF reads `platform.watchlist.all()`, which gives `WatchList(pk=1)` and `WatchList(pk=2)`.
2. For each item, it looks up the URL pattern named `'watchlist_details'` in `watchlist_app/api/urls.py` (`list/<int:pk>/`).
3. It fills `<int:pk>` with the item's `pk` (`1`, `2`).
4. It reads `request` from `serializer.context['request']` to prepend the host (`http://127.0.0.1:8000`), producing `"http://127.0.0.1:8000/watch/list/1/"`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Using a `view_name` that does not exist (such as `'movie-detail'`) | `ImproperlyConfigured: Could not resolve URL for hyperlinked relationship using view name "movie-detail"` | Use the exact `name=` from `urls.py`: `'watchlist_details'` |
| Forgetting `context={'request': request}` in the view | `AssertionError: HyperlinkedRelatedField requires the request in the serializer context` | Pass `context={'request': request}` to `StreamPlatformSerializer(...)` |
| Forgetting `many=True` on a one-to-many relation | `AttributeError` when DRF treats the QuerySet as a single object | Add `many=True` |

## Remember

- `StringRelatedField`, `PrimaryKeyRelatedField`, and `HyperlinkedRelatedField` are lighter alternatives to a full nested serializer.
- `HyperlinkedRelatedField` always needs two things: a matching `view_name` from `urls.py` and `context={'request': request}` in the view.

## Check yourself

Answer first. Then open the answer.

**1. Which serializer relation returns only the `__str__` text of each related item?**

<details>
<summary>Show the answer</summary>

`StringRelatedField`

</details>

**2. Why does `HyperlinkedRelatedField` need `context={'request': request}` in the view?**

<details>
<summary>Show the answer</summary>

So DRF can read the host and scheme from the request and build full URLs like `http://127.0.0.1:8000/watch/list/1/`.

</details>

**3. Where does `view_name='watchlist_details'` come from?**

<details>
<summary>Show the answer</summary>

From `name='watchlist_details'` in `watchlist_app/api/urls.py`.

</details>

---

[Previous: Lesson 23](23-nested-serializers.md) | [All lessons](../README.md) | [Next: Lesson 25](25-review-model-and-serializer.md)
