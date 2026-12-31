# Lesson 18: StreamPlatform API and the new migration

| | |
|---|---|
| **Commit** | `e617acc` Add StreamPlatform API views, URLs, and initial migration |
| **Date** | 2026-12-22 |
| **Installed** | Nothing new |

## Goal

Create the new tables, and add an endpoint to list and create platforms.

## The idea in simple words

Lesson 17 changed the plan of the house. This lesson does the building work: `makemigrations` writes the work order, and `migrate` does the work.

Then the API gets a second door. `/list/` is for titles. `/stream-platforms/` is for platforms.

The order matters when you add data: **platform first, title second**. A title must point to a platform that already exists.

## Commands

```bash
python manage.py makemigrations   # writes 0002_streamplatform_watchlist_delete_movie.py
python manage.py migrate          # applies it to the database
```

## Code, line by line

### `watchlist_app/migrations/0002_streamplatform_watchlist_delete_movie.py`

| Code | Meaning |
|------|---------|
| `dependencies = [('watchlist_app', '0001_initial')]` | Run `0001_initial` first. |
| `migrations.CreateModel(name='StreamPlatform', ...)` | Create the platform table. |
| `migrations.CreateModel(name='WatchList', ...)` | Create the title table. |
| `models.ForeignKey(on_delete=...CASCADE, to='watchlist_app.streamplatform')` | Connect the two tables. |
| `migrations.DeleteModel(name='Movie')` | Delete the old table **and all movies in it**. |

### `watchlist_app/api/serializers.py`

```python
from watchlist_app.models import WatchList, StreamPlatform


class StreamPlatformSerializer(serializers.ModelSerializer):
    class Meta:
        model = StreamPlatform
        fields = "__all__"
```

A `ModelSerializer` for the new model, as in Lesson 14.

### `watchlist_app/api/views.py`

```python
class StreamPlatformAV(APIView):

    def get(self, request):
        platform = StreamPlatform.objects.all()
        serializer = StreamPlatformSerializer(platform, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StreamPlatformSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
```

| Code | Meaning |
|------|---------|
| `StreamPlatform.objects.all()` | Get all platforms. |
| `StreamPlatformSerializer(platform, many=True)` | Convert all of them. |
| `StreamPlatformSerializer(data=request.data)` | Read the input for a new platform. |
| `is_valid()`, `save()` | Check the input, then insert the row. |

### The URLs

```python
# watchlist_app/api/urls.py
urlpatterns = [
    path('list/', WatchListAV.as_view(), name='watchlist_list'),
    path('<int:pk>/', WatchListDetailAV.as_view(), name='watchlist_details'),
    path('stream-platforms/', StreamPlatformAV.as_view(), name='stream_platforms')
]

# watchmate/urls.py
path('watchlist/', include('watchlist_app.api.urls')),
```

| Code | Meaning |
|------|---------|
| `name='watchlist_list'` | The old `movie_...` names were changed to match the new model. |
| `path('stream-platforms/', ...)` | The new endpoint. |
| `path('watchlist/', ...)` | The prefix changed from `/movie/` to `/watchlist/`. |

## Try it

Create the platform first. A title needs an existing platform id.

```bash
curl -X POST http://127.0.0.1:8000/watchlist/stream-platforms/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Netflix", "about": "Streaming", "website": "https://netflix.com"}'

curl -X POST http://127.0.0.1:8000/watchlist/list/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Dark", "storyline": "Time", "platform": 1}'
```

These URLs are for this commit. Lesson 20 changes the prefix to `/watch/`.

| Wrong input | Error |
|-------------|-------|
| `"website": "netflix"` | `{"website": ["Enter a valid URL."]}` |
| `"platform": 1`, but no such platform | `{"platform": ["Invalid pk \"1\" - object does not exist."]}` |

## What happens, step by step

You create a title with `{"title": "Dark", "storyline": "Time", "platform": 1}`:

1. `platform` is a `ForeignKey`, so DRF treats `1` as an id.
2. During `is_valid()`, DRF searches for the platform with id 1.
3. Not found: 400, `Invalid pk "1" - object does not exist.`
4. Found: `validated_data['platform']` is now the **object** `<StreamPlatform: Netflix>`, not the number.
5. `save()` stores its id in the column `platform_id`.
6. In the answer, the platform is a number again:

```json
{"id": 1, "title": "Dark", "storyline": "Time", "active": true, "created": "...", "platform": 1}
```

`active` and `created` appear although you did not send them. The first has a default. Django fills in the second.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `"platform": "Netflix"` | `Incorrect type. Expected pk value, received str.` | Send the id |
| You create the title first | `Invalid pk "1" - object does not exist.` | Create the platform first |
| `"website": "netflix.com"` | `Enter a valid URL.` | Start with `https://` |
| You still use `/movie/list/` | 404 | Use the new prefix |

## Remember

- A `ForeignKey` appears in the JSON as an id.
- Read a migration before you run it. `DeleteModel` removes data.

## Check yourself

Answer first. Then open the answer.

**1. What happens to the old movies when you run migration `0002`?**

<details>
<summary>Show the answer</summary>

They are lost. `DeleteModel` removes the whole table.

</details>

**2. Why does `0002` depend on `0001_initial`?**

<details>
<summary>Show the answer</summary>

It deletes the table that `0001` created, so `0001` must run first.

</details>

**3. Does `StreamPlatform.objects.create(website='bad')` check the URL?**

<details>
<summary>Show the answer</summary>

No. The URL check runs in the serializer or in a form. A direct `create()` skips it.

</details>

---

[Previous: Lesson 17](17-stream-platform-and-watchlist-models.md) | [All lessons](../README.md) | [Next: Lesson 19](19-stream-platform-detail-view.md)
