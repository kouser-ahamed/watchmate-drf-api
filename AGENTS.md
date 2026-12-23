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

## Do not

- Do not rewrite, reorder, renumber or shorten the existing sections.
- Do not delete any existing content in `agent.md`, except an item under `## Next topics in the course` that is now covered.
- Do not add a section for a change that teaches nothing new, such as a typo fix or a rename.

## Language

Write `agent.md` in English. Keep sentences short and simple.
