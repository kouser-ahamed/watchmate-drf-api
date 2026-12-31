# Lesson 12: Field-level and object-level validation

| | |
|---|---|
| **Commit** | `04f7827` Add field and object-level validation to MovieSerializer |
| **Date** | 2026-12-19 |
| **Installed** | Nothing new |

## Goal

Add your own rules for input. Bad data must be rejected before it reaches the database.

## The idea in simple words

DRF already checks simple things: is the field there, and is it text? But it does not know **your** rules. Only you know that a one-letter movie name is wrong.

Think of a form at an office:

- **Field level**: the clerk looks at one box. "This name is too short."
- **Object level**: the clerk looks at the whole form. "The name and the description are the same. That cannot be right."

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
    # Object level validation
    def validate(self, data):
        if data['name'] == data['description']:
            raise serializers.ValidationError("Name and description should not be the same")
        return data

    # Field level validation for name field
    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Name is too short")
        else:
            return value
```

| Code | Meaning |
|------|---------|
| `def validate(self, data):` | **Object level**: checks several fields together. `data` is a dict with all fields. |
| `if data['name'] == data['description']:` | Compare two fields. |
| `raise serializers.ValidationError("...")` | Stop and report an error. `is_valid()` becomes `False`. |
| `return data` | The data is good. You must return it. |
| `def validate_name(self, value):` | **Field level**: the name must be `validate_` + the field name. |
| `value` | Only the value of `name`. |
| `if len(value) < 2:` | Reject a name with fewer than 2 characters. |
| `return value` | Return the good value. You could also return a cleaned value here. |

You do not call these methods. `serializer.is_valid()` calls them.

## The order of checks

1. The field's own checks, such as "is it text?" and "is it present?"
2. `validate_name`
3. `validate`, only if every field passed

## Try it

| Input | Answer |
|-------|--------|
| `{"name": "A", "description": "Testing", "active": true}` | 400 `{"name": ["Name is too short"]}` |
| `{"name": "Avatar", "description": "Avatar", "active": true}` | 400 `{"non_field_errors": ["Name and description should not be the same"]}` |

## What happens, step by step

**Case 1: `{"name": "A", "description": "Testing", "active": true}`**

```text
validate_name("A")   len is 1, and 1 < 2, so raise an error
validate(...)        does not run, because a field failed
is_valid()           False
answer               400 {"name": ["Name is too short"]}
```

**Case 2: `{"name": "Avatar", "description": "Avatar", "active": true}`**

```text
validate_name("Avatar")   len is 6, so return "Avatar"
validate({...})           "Avatar" == "Avatar", so raise an error
is_valid()                False
answer                    400 {"non_field_errors": [...]}
```

**Case 3: `{"name": "Avatar", "description": "Blue", "active": true}`**

Both methods return their data. `is_valid()` is `True`, and the movie is saved.

**How does DRF find `validate_name`?** For each field it builds the text `validate_` + field name, and looks for a method with that name. That is why a typo is dangerous: the method simply never runs.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `validate_nme` (typo) | No error, but the rule never runs | Check the spelling |
| No `return value` | The name becomes `None` | Return it |
| No `return data` in `validate` | An `AssertionError` from DRF | Return it |
| `return ValidationError(...)` | The error is treated as a value | Use `raise` |

## Remember

- A field-level error appears under the field's name.
- An object-level error appears under `non_field_errors`.
- If `validate_name` does not return a value, the name becomes `None`.

## Check yourself

Answer first. Then open the answer.

**1. The name is "A" and the description is "A". Which error do you get?**

<details>
<summary>Show the answer</summary>

Only "Name is too short". The field failed, so `validate` did not run.

</details>

**2. Where do you put a rule that needs two fields?**

<details>
<summary>Show the answer</summary>

In `validate(self, data)`.

</details>

**3. Do you call `validate_name` yourself?**

<details>
<summary>Show the answer</summary>

No. `is_valid()` does it.

</details>

---

[Previous: Lesson 11](11-class-based-views-with-apiview.md) | [All lessons](../README.md) | [Next: Lesson 13](13-validators-and-max-length.md)
