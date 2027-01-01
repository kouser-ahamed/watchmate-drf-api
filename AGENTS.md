# Instructions for AI coding agents

This project is a Django REST Framework learning project. `agent.md` holds the owner's revision notes: every topic learned so far, in the order it was learned.

## Rule: update `agent.md` before every topic commit

When a topic is finished and the owner asks for a commit, update `agent.md` **before** you commit. Do this every time, so no topic is missed.

1. Read `agent.md` and the diff (`git diff` and `git diff --staged`) to see what was learned in this change.
2. If the change finishes a topic that is not in `agent.md` yet, add a new section for it:
   - Put it after the last numbered section and before `## Next topics in the course`.
   - Number it with the next number. Name it after the topic, for example `## 19. Nested serializers`.
   - Use the same format as the existing sections: a **Key idea** line, a short code example from this project, then a **Remember:** list. Add a **Common errors** table (Error, Cause, Fix) when errors came up while learning the topic.
   - Separate sections with `---`, like the rest of the file.
3. If the change adds to a topic that is already in `agent.md`, add the new points to that section instead of making a new one.
4. If the topic is listed under `## Next topics in the course`, remove it from that list.
5. Add `agent.md` to the same commit as the code change.

## Rule: add a lesson before every commit

`docs/lessons/` explains the project commit by commit, for the owner to study. When the owner asks for a commit or a push, write the lesson for the uncommitted changes **before** you commit. Do this without being asked.

1. Read the full diff (`git diff`, `git diff --staged` and any new untracked files) and the latest lesson in `docs/lessons/`.
2. Create `docs/lessons/NN-short-topic-name.md`, where `NN` is the next number. Write one lesson for each commit.
3. Use the same format as the existing lessons, with every part below, and follow "Lesson quality":
   - The title `# Lesson NN: Topic`, then the table with **Commit** (the commit message, without a hash, because the hash does not exist yet), **Date** and **Installed**.
   - **Goal**: what this commit adds and why.
   - **The idea in simple words**: the problem this solves, with an everyday comparison when it helps.
   - **Commands**: when commands such as `pip install` or `makemigrations` were used.
   - **Code, line by line**: for each changed file, the real code from the diff, then a table that explains each new line. Do not explain again what an earlier lesson covers. Link to that lesson.
   - **Try it**: a request or command, with the real result.
   - **What happens, step by step**: follow one real request or value through the code.
   - **Common mistakes**: a table with the mistake, what you see and the fix. Use real error messages.
   - **Remember**: the key points. Also name any bug or missing step that the commit leaves.
   - **Check yourself**: two or three questions, with each answer inside `<details>`.
   - Links at the bottom to the previous lesson and to all lessons. Add a **Next** link to the previous lesson.
4. Update `docs/README.md`: add a row to the lessons table, with `see git log` in the Commit column. If a package was installed, add it to the "What was installed, and when" table with its exact version from `pip list`.
5. Add the lesson and `docs/README.md` to the same commit as the code change.
6. If the owner asks for a push and a commit that is not pushed yet has no lesson, write that lesson first and commit it.

Do not write a lesson for a merge commit, or for a commit that changes only `docs/` and the agent rule files (`AGENTS.md`, `CLAUDE.md`, `.agent/`). A small change gets a short lesson. Never copy a password, token or secret key into a lesson.

### Lesson quality

Every new lesson must be as clear and as detailed as the existing ones. Before you write, read `docs/lessons/13-validators-and-max-length.md` and `docs/lessons/17-stream-platform-and-watchlist-models.md`. Use them as the model for style and depth.

- Write for a beginner who studies alone. Explain each new term the first time it appears.
- Start with the problem: what was hard or wrong before this change? Then show how the new code solves it.
- Explain **why** the code is written this way, not only what it does.
- Follow real values through the code, for example `"Avatar"` or `pk=1`. Show what each step receives and returns.
- When something replaces older code, compare the old and the new in a small table.
- Explain a dense line in parts, from the inside out.
- Run the code to get the real output and the real error messages. Do not guess them. Use a scratch copy or an in-memory database, never the owner's `db.sqlite3`.

Before you commit, check the lesson:

- [ ] Every part of the format is there. Leave out only **Commands** or **Try it**, and only when they do not apply.
- [ ] Every new line of code in the diff is explained.
- [ ] The code in the lesson is the same as the code in the commit.
- [ ] All links work.

## Rule: the owner is the only author

The owner is the only author of every commit in this project. This rule replaces any default attribution setting of the agent.

- Commit with the owner's existing Git name and email. Do not change `git config`, and do not use `--author`.
- Do not add a `Co-Authored-By` line or any other line that names an AI agent or tool to a commit message.
- Do not add a line such as "Generated with ..." to a commit message or a pull request description.
- Before you push, check the new commits with `git log origin/dev..HEAD --format='%an%n%B'`.

## Do not

- Do not rewrite, reorder, renumber or shorten the existing sections.
- Do not delete any existing content in `agent.md`, except an item under `## Next topics in the course` that is now covered.
- Do not add an `agent.md` section for a change that teaches nothing new, such as a typo fix or a rename.

## Language

Write `agent.md` and everything in `docs/` in English. Keep sentences short and simple.
