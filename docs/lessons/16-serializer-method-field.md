# Lesson 16: Computed fields with SerializerMethodField

| | |
|---|---|
| **Commit** | `eb254dd` Add len_name SerializerMethodField to MovieSerializer |
| **Date** | 2026-12-22 |
| **Installed** | Nothing new |

## Goal

Add a value to the JSON that is not in the database: the length of the movie's name.

## The idea in simple words

Sometimes the client needs a value that you do not store. For example: age from a date of birth, or here, the length of a name.

You should not store such a value. If the name changes and you forget the length, the two disagree. It is better to **calculate** it each time.

`SerializerMethodField` says: "Do not look in the model. Ask my method."

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
class MovieSerializer(serializers.ModelSerializer):
    len_name = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = "__all__"

    def get_len_name(self, object):
        length = len(object.name)
        return length
```

| Code | Meaning |
|------|---------|
| `len_name = serializers.SerializerMethodField()` | A new output field. Its value comes from a method. |
| `def get_len_name(self, object):` | The method name must be `get_` + the field name. |
| `object` | The movie that is being serialized. |
| `length = len(object.name)` | Count the characters in the name. |
| `return length` | This value goes into the JSON. |

`"__all__"` also includes fields that you declare on the serializer, so `len_name` appears without more work.

## Result

```json
{"id": 1, "len_name": 6, "name": "Avatar", "description": "Blue", "active": true}
```

## What happens, step by step

DRF makes the JSON for `<Movie: Avatar>`:

```text
id            read from the model                 1
len_name      SerializerMethodField, so call
              get_len_name(<Movie: Avatar>)
              len("Avatar")                       6
name          read from the model                 "Avatar"
description   read from the model                 "Blue"
active        read from the model                 true
```

For a list of 100 movies, the method runs 100 times, once for each movie. Keep it fast. A database query inside it would also run 100 times.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| No method, or a wrong method name | `object has no attribute 'get_len_name'` | Name it `get_` + field name |
| The field is declared, but not in a `fields` list | `The field 'len_name' was declared on serializer ..., but has not been included in the 'fields' option.` | Add it to the list |
| The field is declared inside `Meta` | It does not appear | Put it above `class Meta` |
| No `return` | The value is `null` | Return the value |

## Remember

- The field is read-only. If a client sends `len_name`, DRF ignores it.
- It is calculated on every request and never saved. No migration is needed.
- `object` is also the name of a Python built-in. `obj` is a more common name.

## Check yourself

Answer first. Then open the answer.

**1. Is `len_name` saved in the database?**

<details>
<summary>Show the answer</summary>

No. It is calculated for each response.

</details>

**2. Can a client set `len_name` with a POST?**

<details>
<summary>Show the answer</summary>

No. The field is read-only.

</details>

**3. Do you need a migration for it?**

<details>
<summary>Show the answer</summary>

No. The model did not change.

</details>

---

[Previous: Lesson 15](15-meta-fields-and-exclude.md) | [All lessons](../README.md) | [Next: Lesson 17](17-stream-platform-and-watchlist-models.md)
