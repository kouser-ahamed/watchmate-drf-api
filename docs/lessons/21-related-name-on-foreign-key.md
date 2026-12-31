# Lesson 21: Reverse access with related_name

| | |
|---|---|
| **Commit** | `9edcf5d` Add related_name='watchlist' to WatchList platform ForeignKey |
| **Date** | 2026-12-23 |
| **Installed** | Nothing new |

## Goal

Give a clear name to the reverse side of the relation: from a platform to its titles.

## The idea in simple words

A `ForeignKey` is a road between two tables, and you can drive in both directions:

- **Forward**: from Dark to its platform. The name is the field: `title.platform`.
- **Reverse**: from Netflix to all its titles. There is no field for this in `StreamPlatform`, so Django invents a name: `watchlist_set`.

`related_name='watchlist'` replaces the invented name with your own. `platform.watchlist.all()` reads almost like English: "the platform's watchlist, all of it".

## Code, line by line

### `watchlist_app/models.py`

```python
platform = models.ForeignKey(StreamPlatform, on_delete=models.CASCADE, related_name='watchlist')
```

| Code | Meaning |
|------|---------|
| `ForeignKey(StreamPlatform, ...)` | Each title has one platform. |
| `on_delete=models.CASCADE` | Delete the titles together with their platform. |
| `related_name='watchlist'` | New: `platform.watchlist` gives access to the platform's titles. |

## The two directions

```python
title = WatchList.objects.get(pk=1)
title.platform                 # forward: one StreamPlatform

platform = StreamPlatform.objects.get(pk=1)
platform.watchlist.all()       # reverse: all titles of this platform
```

Without `related_name`, the reverse name is `platform.watchlist_set`.

## A migration is still needed

This commit has no migration file. Django records `related_name` in migrations, so this check reports a change:

```bash
python manage.py makemigrations --check --dry-run
```

```text
Migrations for 'watchlist_app':
  watchlist_app/migrations/0003_alter_watchlist_platform.py
    ~ Alter field platform on watchlist
```

The database columns stay the same, so the API works now. To finish the job, run `makemigrations` and `migrate`, then commit the new file.

## Try it

```bash
python manage.py shell
```

Then type the example from "The two directions".

## What happens, step by step

`platform.watchlist.all()` for Netflix (id 1):

1. `platform.watchlist` is a **manager**. It is a starting point for queries, like `WatchList.objects`, but only for this platform.
2. `.all()` makes a query that is similar to `SELECT ... WHERE platform_id = 1`.
3. The result is a QuerySet: `<QuerySet [<WatchList: Dark>]>`.

You can also use other query methods:

```text
platform.watchlist.count()               how many titles
platform.watchlist.filter(active=True)   only the active titles
```

Without the reverse name, you can write the same query as `WatchList.objects.filter(platform=platform)`.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `for t in platform.watchlist:` | `'RelatedManager' object is not iterable` | Add `.all()` |
| You still use `watchlist_set` | `object has no attribute 'watchlist_set'` | Use `watchlist` |
| `title.watchlist` | `AttributeError`, because this is the wrong direction | Use `title.platform` |
| Two keys to the same model with one `related_name` | An error from `manage.py check` | Use different names |

## Remember

- `related_name` is used from the "one" side to reach the "many" side.
- It prepares the next topic. A nested serializer uses this name to show the titles inside each platform.

## Check yourself

Answer first. Then open the answer.

**1. On which model do you write `related_name`, and on which do you use it?**

<details>
<summary>Show the answer</summary>

You write it in `WatchList`, on the `ForeignKey`. You use it from a `StreamPlatform` object.

</details>

**2. Did the database columns change?**

<details>
<summary>Show the answer</summary>

No. The name exists only in Python. Django still wants a migration, to record the change.

</details>

**3. What does `platform.watchlist.all()` return for a platform without titles?**

<details>
<summary>Show the answer</summary>

An empty QuerySet, not an error.

</details>

---

[Previous: Lesson 20](20-change-url-prefix-to-watch.md) | [All lessons](../README.md) | [Next: Lesson 22](22-revision-notes-and-agent-rules.md)
