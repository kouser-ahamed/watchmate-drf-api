# Lesson 15: Choose fields with fields and exclude

| | |
|---|---|
| **Commit** | `db1eee2` Add commented Meta fields and exclude examples in MovieSerializer |
| **Date** | 2026-12-21 |
| **Installed** | Nothing new |

## Goal

Note the other two ways to choose fields. The new lines are comments, so the API did not change.

## The idea in simple words

Not everything in the database should be public. Imagine a user table with a password column. You must be able to choose what goes out.

Think of a guest list:

- `"__all__"`: everybody comes in.
- `fields = [...]`: only the people on this list come in.
- `exclude = [...]`: everybody comes in, except these people.

## Code, line by line

### `watchlist_app/api/serializers.py`

```python
    class Meta:
        model = Movie
        fields = "__all__"
       # fields = ['id', 'name', 'description']
       # exclude = ['active']
```

| Code | Meaning |
|------|---------|
| `fields = "__all__"` | Active: show every field. |
| `# fields = ['id', 'name', 'description']` | Example: show only these fields. |
| `# exclude = ['active']` | Example: show every field except `active`. |

## Which one to use

| Option | Output keys for `Movie` |
|--------|-------------------------|
| `fields = "__all__"` | `id`, `name`, `description`, `active` |
| `fields = ['id', 'name', 'description']` | `id`, `name`, `description` |
| `exclude = ['active']` | `id`, `name`, `description` |

## What happens, step by step

The same movie with each option:

```text
fields = "__all__"                       {"id": 1, "name": "Avatar", "description": "Blue", "active": true}
fields = ['id', 'name', 'description']   {"id": 1, "name": "Avatar", "description": "Blue"}
exclude = ['active']                     {"id": 1, "name": "Avatar", "description": "Blue"}
```

The last two look the same today. Now add a new model field, `secret_note`:

- With `fields = [...]`, it stays hidden, because it is not on the list.
- With `exclude = ['active']`, it becomes public at once.

A hidden field also cannot be **set** through the API. If a client sends `"active": false` while `active` is hidden, DRF ignores it.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| Both options together | `Cannot set both 'fields' and 'exclude' options` | Keep one |
| `exclude = 'active'` | ``The `exclude` option must be a list or tuple. Got str.`` | Use `['active']` |
| `exclude = ('active')` | The same error: this is text, not a tuple | Use `['active']` |

## Remember

- Use `fields` or `exclude`, never both.
- `exclude` needs a list, even for one field: `['active']`.
- A list of names is the safest choice for private data. With `"__all__"` or `exclude`, a new model field appears in the API automatically.

## Check yourself

Answer first. Then open the answer.

**1. Which option is the safest for private data?**

<details>
<summary>Show the answer</summary>

`fields = [...]`, because new fields stay hidden until you add them.

</details>

**2. Did this commit change the API?**

<details>
<summary>Show the answer</summary>

No. The new lines are comments.

</details>

---

[Previous: Lesson 14](14-model-serializer.md) | [All lessons](../README.md) | [Next: Lesson 16](16-serializer-method-field.md)
