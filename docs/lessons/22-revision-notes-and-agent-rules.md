# Lesson 22: Revision notes and rules for AI agents

| | |
|---|---|
| **Commit** | `4fed4c2` Add agent revision notes (agent.md) and AI agent rules |
| **Date** | 2026-12-23 |
| **Installed** | Nothing new |

## Goal

Save short revision notes, and tell AI coding agents how to keep them up to date. No Python code changed.

## The idea in simple words

An AI agent starts each session without knowing your habits. `AGENTS.md` is a note on the door: "Before you commit, do these steps." The agent reads it each time, so you do not have to repeat yourself.

Why is `CLAUDE.md` so short? Different tools look for different file names. If you copy the rules into each file, the copies soon disagree. One file holds the rules, and the others point to it. This is the same idea as in Lesson 17: write a fact **once** and refer to it.

## The files

| File | Job |
|------|-----|
| `agent.md` | Short revision notes, organised by topic |
| `AGENTS.md` | Rules for AI coding agents that work in this project |
| `CLAUDE.md` | Contains only `@AGENTS.md`, so Claude Code loads the same rules |
| `.agent/rules/revision-notes.md` | A short rule that points other tools to `AGENTS.md` |

## How it works, line by line

`CLAUDE.md`:

```text
@AGENTS.md
```

| Part | Meaning |
|------|---------|
| `@` | Import another file. |
| `AGENTS.md` | The file to import. The rules live in one place only. |

The main rule in `AGENTS.md`, in short:

1. Read the notes and the diff.
2. Add a section for a new topic, or extend an existing section.
3. Remove the topic from "Next topics in the course".
4. Commit the notes together with the code.

## `agent.md` and `docs/lessons/`

| `agent.md` | `docs/lessons/` |
|------------|-----------------|
| One section for each topic | One file for each commit |
| Short, for quick revision | Full, with code explained line by line |

The lessons were added after this commit.

## What happens, step by step

1. You finish a topic and say "commit".
2. The agent has already read `CLAUDE.md`, which imports `AGENTS.md`.
3. It reads the diff to see what is new.
4. It updates the notes.
5. It commits the code and the notes together.
6. Later, `git show` for that commit gives you the code and its explanation.

The rule works when an **agent** makes the commit. If you type `git commit` yourself, no agent runs, so no notes are written.

## Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| You write rules in `agent.md` | That file is for notes, so agents may not follow them | Write them in `AGENTS.md` |
| You copy the rules into `CLAUDE.md` | Two versions that can disagree | Keep only `@AGENTS.md` |
| You commit first and write notes later | Topics are forgotten | Write the notes before the commit |

## Remember

- `agent.md` and `AGENTS.md` are two different files. The first holds notes. The second holds rules.
- Notes are most useful when they are written in the same commit as the code.

## Check yourself

Answer first. Then open the answer.

**1. Where do you change a rule for the agents?**

<details>
<summary>Show the answer</summary>

In `AGENTS.md`.

</details>

**2. What does the `@` in `@AGENTS.md` do?**

<details>
<summary>Show the answer</summary>

It imports the content of that file.

</details>

---

[Previous: Lesson 21](21-related-name-on-foreign-key.md) | [All lessons](../README.md) | [Next: Lesson 23](23-nested-serializers.md)
