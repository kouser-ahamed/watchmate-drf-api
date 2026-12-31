# Lesson 13: Validator functions and max_length

| | |
|---|---|
| **Commit** | `07a761b` Add name_length validator, max_length constraints, and partial-safe validate in MovieSerializer |
| **Date** | 2026-12-19 |
| **Installed** | Nothing new |

## Goal

Learn the third kind of validation, a reusable validator function. Also limit text length and make `validate` safe for partial updates.

## The idea in simple words

`validate_name` from Lesson 12 has a limit: it lives inside one serializer. If ten serializers need the rule "at least 2 characters", you must write it ten times.

A **validator** is the same rule as a separate function, like a rubber stamp. You make it once and use it on any field:

```python
name = serializers.CharField(max_length=50, validators=[name_length])
```

The second idea is **partial updates**. Imagine a client that wants to change only `active`. It does not send `name`. The old code, `data['name']`, then looks for something that is not there.

## Code, line by line

### `watchlist_app/api/serializers.py`: the validator

```python
def name_length(value):
    if len(value) < 2:
        raise serializers.ValidationError("Name is too short")
    else:
        return value

class MovieSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=50, validators=[name_length])
    description = serializers.CharField(max_length=200)
    active = serializers.BooleanField()
```

| Code | Meaning |
|------|---------|
| `def name_length(value):` | A normal function outside the class. Any serializer can use it. |
| `raise serializers.ValidationError(...)` | Report bad input. |
| `return value` | DRF ignores what a validator returns. Only the `raise` matters. |
| `max_length=50` | The same limit as the model. Longer text gives a clean 400 error. |
| `validators=[name_length]` | A list of functions to run on this field. There are no `()` after the name. |
| `max_length=200` | The limit for the description. |

### The safer `validate`

```python
    def validate(self, data):
        name = data.get('name', getattr(self.instance, 'name', None))
        description = data.get('description', getattr(self.instance, 'description', None))
        if name is not None and name == description:
            raise serializers.ValidationError("Name and description should not be the same")
        return data
```

| Code | Meaning |
|------|---------|
| `self.instance` | The existing movie during an update. It is `None` during a create. |
| `getattr(self.instance, 'name', None)` | Read the old name. If there is no object, use `None`. |
| `data.get('name', <old name>)` | Use the new name if it was sent. Otherwise use the old one. |
| `if name is not None and name == description:` | Compare only when there is a real name. |

Why change it? `data['name']` raises `KeyError` when a partial update does not send `name`.

`validate_name` from Lesson 12 is commented out, because `name_length` does the same job.

## Three kinds of validation

| Kind | Where | Use it for |
|------|-------|------------|
| Field level | `validate_<field>` method | One field in one serializer |
| Object level | `validate` method | Rules between fields |
| Validator | Function in `validators=[...]` | One rule used in many places |

## Try it

A name with 51 characters gives:

```json
{"name": ["Ensure this field has no more than 50 characters."]}
```

## What happens, step by step

**The checks on `name`**

```text
"A"           max_length: 1 is fine    name_length: 1 < 2     error: Name is too short
"Avatar"      max_length: 6 is fine    name_length: 6 is fine valid
51 letters    max_length: too long                            error: no more than 50 characters
```

**The safe `validate`, from the inside out**

```python
name = data.get('name', getattr(self.instance, 'name', None))
```

1. `self.instance` is the old movie, or `None` for a new one.
2. `getattr(self.instance, 'name', None)` asks: "What was the old name?" No old movie gives `None`.
3. `data.get('name', ...)` asks: "Did the client send a new name?" Yes: use it. No: use the old name.

The old movie has the name `Avatar` and the description `Blue`:

| Situation | `data` | `name` | `description` | Result |
|-----------|--------|--------|---------------|--------|
| Create | both sent | from `data` | from `data` | Compare the new values |
| Partial: only `active` | `{"active": false}` | `Avatar` (old) | `Blue` (old) | Valid |
| Partial: only `description` | `{"description": "Avatar"}` | `Avatar` (old) | `Avatar` (new) | Error: they are the same |

The last row shows why this matters. The client sent one field, but the finished movie would break the rule.

The views in this project do not use `partial=True` yet. This code is ready for that day.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `validators=[name_length()]` | `TypeError`: missing argument `value` | Remove the `()` |
| `validators=name_length` | An error, because it must be a list | Use `[name_length]` |
| `data['name']` in a partial update | `KeyError: 'name'` | Use `data.get(...)` |
| The validator returns `False` for bad input | The bad value is accepted | Use `raise` |

## Remember

- Pass the function `name_length`, not the call `name_length()`.
- A validator runs before `validate_<field>`.

## Check yourself

Answer first. Then open the answer.

**1. When is a validator better than `validate_<field>`?**

<details>
<summary>Show the answer</summary>

When more than one field or serializer needs the same rule.

</details>

**2. What is `self.instance` during a POST?**

<details>
<summary>Show the answer</summary>

`None`, because there is no old object.

</details>

**3. Why does the code check `name is not None`?**

<details>
<summary>Show the answer</summary>

If both values are `None`, they are equal. That would give a wrong error.

</details>

---

[Previous: Lesson 12](12-field-and-object-validation.md) | [All lessons](../README.md) | [Next: Lesson 14](14-model-serializer.md)
