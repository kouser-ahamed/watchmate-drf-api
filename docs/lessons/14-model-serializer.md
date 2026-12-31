# Lesson 14: ModelSerializer

| | |
|---|---|
| **Commit** | `5c014d8` Refactor MovieSerializer to ModelSerializer with field and object validation |
| **Date** | 2026-12-21 |
| **Installed** | Nothing new |

## Goal

Let DRF build the serializer from the model. This removes a lot of repeated code.

## The idea in simple words

Look at what you wrote before. The model says "name, text, maximum 50". The serializer said the same thing again. If you change one and forget the other, you have a bug.

`ModelSerializer` reads the model and writes that part for you. The difference is like copying a form by hand or using a photocopier.

You still write what the machine cannot know: your own rules, in `validate` and `validate_name`.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
from rest_framework import serializers

from watchlist_app.models import Movie


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"

    def validate(self, data):
        if data['name'] == data['description']:
            raise serializers.ValidationError("Name and description should not be the same")
        else:
            return data

    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Name is too short")
        else:
            return value
```

| Code | Meaning |
|------|---------|
| `serializers.ModelSerializer` | A serializer that reads a model and builds itself. |
| `class Meta:` | An inner class that holds settings. |
| `model = Movie` | The model to read. |
| `fields = "__all__"` | Use every field of the model. |
| `def validate(...)`, `def validate_name(...)` | Your own rules still work in the same way. |

The old `Serializer` version stays below as comments.

## What you no longer write

| Before | Now |
|--------|-----|
| `id`, `name`, `description`, `active` fields | Built from the model |
| `max_length=50` | Copied from the model |
| `create()` | Built in |
| `update()` | Built in |

## A small difference: `active`

The model says `active` has `default=True`. `ModelSerializer` knows this, so `active` is now optional. In the old serializer it was required.

## A step back to notice

This `validate` uses `data['name']` again, not the safer version from Lesson 13. It works for POST and PUT, because both fields are required there. With `partial=True` it could raise `KeyError`.

## What happens, step by step

How DRF builds the fields from `Movie`:

```text
Model field                          Serializer field built by DRF
id (automatic)                       BigIntegerField(read_only=True)
CharField(max_length=50)             CharField(max_length=50)
CharField(max_length=200)            CharField(max_length=200)
BooleanField(default=True)           BooleanField(required=False)
```

You can see it yourself. Run `python manage.py shell` in this version and type:

```text
from watchlist_app.api.serializers import MovieSerializer
print(repr(MovieSerializer()))
```

The views did not change at all. They still call `is_valid()`, `save()` and `.data`. This is the benefit of keeping the conversion in its own class.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| No `fields` and no `exclude` in `Meta` | An `AssertionError` that asks for `fields` | Add `fields = "__all__"` |
| `fields = "all"` | An error, because it is not the special word | Write `"__all__"` |
| `validate_name` inside `class Meta` | The rule never runs | Move it to the serializer class |
| `class meta:` in lowercase | DRF cannot find the settings | Write `Meta` |

## Remember

- Use `ModelSerializer` when the JSON looks like the model.
- Use `Serializer` when the data does not come from one model.

## Check yourself

Answer first. Then open the answer.

**1. Which two methods do you no longer write?**

<details>
<summary>Show the answer</summary>

`create()` and `update()`.

</details>

**2. Where does the 50-character limit come from now?**

<details>
<summary>Show the answer</summary>

From `max_length=50` in the model.

</details>

**3. Can you still add your own validation?**

<details>
<summary>Show the answer</summary>

Yes. All three kinds from Lessons 12 and 13 still work.

</details>

---

[Previous: Lesson 13](13-validators-and-max-length.md) | [All lessons](../README.md) | [Next: Lesson 15](15-meta-fields-and-exclude.md)
