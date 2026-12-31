# Lesson 19: StreamPlatform detail view

| | |
|---|---|
| **Commit** | `8a01182` Add StreamPlatformDetailAV view and URL route |
| **Date** | 2026-12-22 |
| **Installed** | Nothing new |

## Goal

Read, update and delete one platform. Both models now have full CRUD.

## The idea in simple words

You already know every line of this code. It is Lesson 11 with another model. That is good news: once you know the pattern, you can build an API for any model.

```text
List class    /stream-platforms/        GET all, POST
Detail class  /stream-platforms/<id>/   GET one, PUT, DELETE
```

## Code, line by line

### `watchlist_app/api/views.py`

```python
class StreamPlatformDetailAV(APIView):

    def get(self, request, pk):
        try:
            platform = StreamPlatform.objects.get(pk=pk)
        except StreamPlatform.DoesNotExist:
            return Response({'error': 'StreamPlatform not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = StreamPlatformSerializer(platform)
        return Response(serializer.data)

    def put(self, request, pk):
        platform = StreamPlatform.objects.get(pk=pk)
        serializer = StreamPlatformSerializer(platform, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        platform = StreamPlatform.objects.get(pk=pk)
        platform.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
```

| Code | Meaning |
|------|---------|
| `def get(self, request, pk):` | Read one platform. |
| `except StreamPlatform.DoesNotExist:` | Each model has its own `DoesNotExist`. |
| `StreamPlatformSerializer(platform, data=request.data)` | Old object + new data = update. |
| `serializer.save()` | Runs the built-in `update()`. |
| `platform.delete()` | Deletes the platform **and all its titles**, because of `CASCADE`. |

### `watchlist_app/api/urls.py`

```python
    path('stream-platforms/', StreamPlatformAV.as_view(), name='stream_platforms'),
    path('stream-platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream_platform_details'),
```

| Code | Meaning |
|------|---------|
| `'stream-platforms/<int:pk>/'` | Fixed text, then a number. For example `stream-platforms/1/`. |

## What is still missing

`put` and `delete` do not catch `DoesNotExist`. An unknown id gives 500, as in Lesson 10.

## What happens, step by step

Netflix has the id 1 and one title, Dark. The client sends `DELETE /stream-platforms/1/` under the app's prefix:

1. `StreamPlatform.objects.get(pk=1)` finds Netflix.
2. `platform.delete()` starts.
3. Django looks for rows that point to Netflix. It finds Dark.
4. `CASCADE` says: delete them too. Dark is removed, and then Netflix.
5. The client gets 204. The answer does not say that Dark is also gone.
6. The title list is now `[]`.

One small request can remove many rows. Real products often use `PROTECT` for important data.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Copy and paste with `WatchList.DoesNotExist` | The exception is not caught: 500 | Use `StreamPlatform.DoesNotExist` |
| Two routes with the same `name=` | A URL lookup by name can give the wrong URL | Use unique names |
| No comma between two `path(...)` lines | A `TypeError` or `SyntaxError` | Add the comma |

## Remember

- The usual pattern is two classes for each model: one for the list, one for the detail.
- `WatchListDetailAV` and `StreamPlatformDetailAV` are almost the same. DRF's generic views remove this repetition.

## Check yourself

Answer first. Then open the answer.

**1. Why does a model need two view classes?**

<details>
<summary>Show the answer</summary>

The list URL has no id and the detail URL has one. They also support different methods.

</details>

**2. What answer do you get for PUT with an unknown id?**

<details>
<summary>Show the answer</summary>

500, because `put` does not catch `DoesNotExist`.

</details>

**3. You delete a platform with 50 titles. How many rows disappear?**

<details>
<summary>Show the answer</summary>

51: the platform and its 50 titles.

</details>

---

[Previous: Lesson 18](18-stream-platform-api-and-migration.md) | [All lessons](../README.md) | [Next: Lesson 20](20-change-url-prefix-to-watch.md)
