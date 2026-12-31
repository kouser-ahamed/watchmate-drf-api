# Lesson 17: Two related models with ForeignKey

| | |
|---|---|
| **Commit** | `0665e43` Replace Movie with StreamPlatform and WatchList models, serializers, and views |
| **Date** | 2026-12-22 |
| **Installed** | Nothing new |

## Goal

Replace `Movie` with two related models. One platform, such as Netflix, has many titles.

```text
StreamPlatform (one)  ---->  WatchList (many)
```

## The idea in simple words

Suppose you store the platform inside each title:

| title | platform name | platform website |
|-------|---------------|------------------|
| Dark | Netflix | netflix.com |
| Ozark | Netflix | netflix.com |

Netflix is written twice. If the website changes, you must correct every row. With 1000 titles, that is 1000 corrections.

The solution is two tables. Write Netflix **once**, and let each title point to it:

| StreamPlatform id | name |
|---|---|
| 1 | Netflix |

| WatchList title | platform_id |
|---|---|
| Dark | 1 |
| Ozark | 1 |

That pointer is a **ForeignKey**. It works like a phone contact: you save the person once, and every message only refers to that contact.

## Code, line by line

### `watchlist_app/models.py`

```python
class StreamPlatform(models.Model):
    name = models.CharField(max_length=30)
    about = models.CharField(max_length=150)
    website = models.URLField(max_length=100)

    def __str__(self):
        return self.name

class WatchList(models.Model):
    title = models.CharField(max_length=50)
    storyline = models.CharField(max_length=200)
    platform = models.ForeignKey(StreamPlatform, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

| Code | Meaning |
|------|---------|
| `class StreamPlatform(models.Model):` | The table for platforms. |
| `name`, `about` | Text columns with length limits. |
| `models.URLField(max_length=100)` | Text that must be a valid URL when it is validated. |
| `class WatchList(models.Model):` | The table for titles. It replaces `Movie`. |
| `title`, `storyline` | The new names for `name` and `description`. |
| `models.ForeignKey(StreamPlatform, ...)` | Each title belongs to one platform. The column in the database is `platform_id`. |
| `on_delete=models.CASCADE` | When a platform is deleted, delete its titles too. |
| `active = models.BooleanField(default=True)` | The same as before. |
| `models.DateTimeField(auto_now_add=True)` | Save the date and time once, when the row is created. |

### `watchlist_app/admin.py`

```python
from watchlist_app.models import StreamPlatform, WatchList
# Register your models here.
admin.site.register(WatchList)
admin.site.register(StreamPlatform)
```

Both new models appear in the admin panel. `Movie` is gone.

### `watchlist_app/api/serializers.py`

```python
class WatchListSerializer(serializers.ModelSerializer):
    class Meta:
        model = WatchList
        fields = "__all__"
```

The serializer now uses `WatchList`. `get_len_name`, `validate` and `validate_name` were commented out, because they use the old fields `name` and `description`. So the custom validation rules are not active any more.

### `watchlist_app/api/views.py`

```python
class WatchListAV(APIView):

    def get(self, request):
        watchlists = WatchList.objects.all()
        serializer = WatchListSerializer(watchlists, many=True)
        return Response(serializer.data)
```

The logic is the same as in Lesson 11. Only the names changed:

| Old | New |
|-----|-----|
| `Movie` | `WatchList` |
| `MovieSerializer` | `WatchListSerializer` |
| `MovieListAV` | `WatchListAV` |
| `MovieDetailAV` | `WatchListDetailAV` |
| `'Movie not found'` | `'WatchList not found'` |

`urls.py` imports the new classes. The URL still starts with `/movie/` in this commit.

## This commit is not complete alone

The models changed, but the migration came in the next commit. At this point the API raises:

```text
OperationalError: no such table: watchlist_app_watchlist
```

Lesson 18 fixes it.

## What happens, step by step

**Reading a relation**

1. The row for Dark has `platform_id = 1`.
2. In Python, `dark.platform_id` gives the number `1`.
3. `dark.platform` gives the whole object `<StreamPlatform: Netflix>`.
4. So `dark.platform.name` gives `"Netflix"`.

**Deleting with `CASCADE`**

1. You delete Netflix.
2. Dark and Ozark now point to something that is gone.
3. `CASCADE` answers: "Then delete them too."

Other choices for `on_delete`:

| Option | When the platform is deleted |
|--------|------------------------------|
| `CASCADE` | Its titles are deleted too |
| `PROTECT` | Django refuses to delete the platform |
| `SET_NULL` | The titles stay, with an empty platform. This needs `null=True` |

**`auto_now_add` or `auto_now`?** `auto_now_add=True` saves the time once, at creation. `auto_now=True` saves it again at each save.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| No `on_delete` | `missing 1 required positional argument: 'on_delete'` | Add `on_delete=models.CASCADE` |
| The key is on the wrong side | A platform could have only one title | Put it in `WatchList` |
| New models without a migration | `no such table` | `makemigrations`, then `migrate` |
| An old import such as `import Movie` | `ImportError` | Update every file that used it |

## Remember

- Put the `ForeignKey` on the "many" side.
- After every model change, run `makemigrations` and `migrate`, and commit the migration together with the model.

## Check yourself

Answer first. Then open the answer.

**1. Why is the `ForeignKey` in `WatchList` and not in `StreamPlatform`?**

<details>
<summary>Show the answer</summary>

Each title has one platform, so each title can hold one pointer. A platform has many titles.

</details>

**2. What is the name of the database column for `platform`?**

<details>
<summary>Show the answer</summary>

`platform_id`.

</details>

**3. What happens to the titles when their platform is deleted?**

<details>
<summary>Show the answer</summary>

They are deleted too, because of `CASCADE`.

</details>

---

[Previous: Lesson 16](16-serializer-method-field.md) | [All lessons](../README.md) | [Next: Lesson 18](18-stream-platform-api-and-migration.md)
