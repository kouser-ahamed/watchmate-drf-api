# Lesson 02: README and setup guide

| | |
|---|---|
| **Commit** | `6340cdf` Add Ubuntu setup README and remove LEARNING.md |
| **Date** | 2026-12-13 |
| **Installed** | Nothing new |

## Goal

Write a guide so that anyone can run the project on a new Ubuntu computer. No Python code changed.

## The idea in simple words

Imagine you give your project to a friend. Your friend has an empty computer. The README must answer one question: "What do I type, and in which order?"

The most important idea here is the **virtual environment**. Think of it as a separate toolbox for each project. Project A can use Django 4 and project B can use Django 6, and they do not disturb each other. Without it, all projects share one toolbox, and an update for one project can break another.

## What changed

- `README.md` was added.
- `LEARNING.md`, the list of learning videos, was removed.

## The setup commands, line by line

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
git clone https://github.com/kouser-ahamed/watchmate-drf-api.git
cd watchmate-drf-api
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install Django==6.1.4
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

| Command | Meaning |
|---------|---------|
| `sudo apt update` | Refresh Ubuntu's list of available packages. |
| `sudo apt install python3 python3-venv python3-pip` | Install Python, the virtual environment tool and pip. |
| `git clone ...` | Download the repository. |
| `cd watchmate-drf-api` | Enter the folder that contains `manage.py`. |
| `python3 -m venv venv` | Create a private place for this project's packages. |
| `source venv/bin/activate` | Use that private place in this terminal. The prompt now starts with `(venv)`. |
| `pip install --upgrade pip` | Update pip, Python's package installer. |
| `pip install Django==6.1.4` | Install exactly this version. `==` pins the version. |
| `python manage.py migrate` | Create `db.sqlite3` and all tables. |
| `python manage.py createsuperuser` | Create an admin login. |
| `python manage.py runserver` | Start the local server on port 8000. |

pip also installs `asgiref` and `sqlparse`, because Django needs them.

## `venv` or `menv`?

The README uses the name `venv`. The folder on the owner's computer is `menv`. The name is a free choice. Use the name of the folder that you created:

```bash
source menv/bin/activate
```

## What happens, step by step

What `source venv/bin/activate` really does:

1. Before: typing `python` starts the system Python, or no program at all.
2. The `activate` script puts `venv/bin` at the front of `PATH`. `PATH` is the list of folders where the terminal looks for programs.
3. After: typing `python` or `pip` finds the copy in `venv/bin` first.
4. So `pip install Django` puts Django inside `venv/`, not in the system.
5. A new terminal has the normal `PATH` again. That is why you must activate it each time.

## Common mistakes

| Mistake | What you see | Fix |
|---------|--------------|-----|
| `python3-venv` is not installed | `ensurepip is not available` | `sudo apt install python3-venv` |
| New terminal, not activated | `No module named 'django'` | Activate again |
| You are in the wrong folder | `can't open file 'manage.py'` | `cd` to the folder with `manage.py` |
| The server is already running | `That port is already in use.` | Stop it, or use `runserver 8001` |

## Remember

- Never commit the virtual environment. Commit the install steps instead.
- Pin versions, so that every computer gets the same result.
- Activate the environment again in every new terminal.

## Check yourself

Answer first. Then open the answer.

**1. Why is `venv/` not saved in Git?**

<details>
<summary>Show the answer</summary>

It is large, and it is made for one computer. Anyone can build it again from the install commands.

</details>

**2. What does `==6.1.4` do in the install command?**

<details>
<summary>Show the answer</summary>

It installs exactly that version, so every computer has the same one.

</details>

**3. How can you see that the environment is active?**

<details>
<summary>Show the answer</summary>

The prompt starts with its folder name, for example `(venv)`.

</details>

---

[Previous: Lesson 01](01-project-setup-and-movie-model.md) | [All lessons](../README.md) | [Next: Lesson 03](03-movie-list-json-endpoint.md)
