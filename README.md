# Skills

Single source of truth for my skills. This repo is a Claude plugin marketplace.

| Plugin                  | Where it is used         |
| ----------------------- | ------------------------ |
| `plugins/chat-skills`   | Claude app (Chat/Cowork) |
| `plugins/code-skills`   | Claude Code only         |
| `plugins/shared-skills` | Everywhere               |

- New skill: `plugins/<plugin>/skills/<skill-name>/SKILL.md`
- Unfinished skills live in `drafts/`; they are not listed in the marketplace.
- Edit skills only in this repo. After a push, open **Customize → Plugins → Update** in the Claude app.

## Skills

| Skill      | Plugin          | What it does                                                 |
| ---------- | --------------- | ------------------------------------------------------------ |
| `pitch-me` | `chat-skills`   | Get familiar with a topic fast                               |
| `teach-me` | `chat-skills`   | Learn the essentials of a topic from zero, as a lesson       |
| `council`  | `shared-skills` | Independent agents debate a question and rule on one verdict |
| `distill`  | `shared-skills` | Remove the noise from a text, keep all the information       |
