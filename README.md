# Kalender's Skills

My agent skills, shipped as one Claude plugin. This repo is the single source of truth: I edit skills only here.

Skills are grouped into buckets by what they are for, such as engineering work or learning a topic. Each bucket is a folder under [`skills/`](./skills), with its own README.

## Installation

The repo is a plugin marketplace (`kalender`) with one plugin (`kalender-skills`). Installing the plugin gives you every skill in it.

<details>
<summary><strong>Claude Code</strong></summary>

In your shell:

```bash
claude plugin marketplace add itskalender/skills
claude plugin install kalender-skills@kalender
```

Or in one step: `claude plugin install kalender-skills --marketplace itskalender/skills`. Or inside a session: `/plugin marketplace add itskalender/skills`, then `/plugin install kalender-skills@kalender`.

Skills are namespaced by the plugin, e.g. `/kalender-skills:teach-me`.

**Updates.** Auto-update is off by default for third-party marketplaces. Turn it on in `/plugin` → **Marketplaces** → `kalender`, or update by hand: `claude plugin marketplace update kalender` refreshes the listing, then `claude plugin update kalender-skills@kalender` installs the new copy, and `/reload-plugins` loads it into a running session. The plugin has no `version` field, so every commit to this repo is a new version.

**For a team.** Commit this to the project's `.claude/settings.json` so collaborators get the marketplace offered:

```json
{
  "extraKnownMarketplaces": {
    "kalender": { "source": { "source": "github", "repo": "itskalender/skills" } }
  }
}
```

Each collaborator still runs `claude plugin install kalender-skills@kalender --scope project` once per clone.

</details>

<details>
<summary><strong>Claude app</strong> (Chat / Cowork)</summary>

1. Open **Customize → Plugins** (or **Plugins** in the desktop sidebar).
2. Select **Add → Add marketplace** and enter `itskalender/skills`.
3. Find `kalender-skills` in the list and add it.

**Updates.** On the marketplace, select **Check for updates** to pull the latest commit, or turn on **Sync automatically**.

</details>

<details>
<summary><strong>Any other agent</strong></summary>

```bash
npx skills@latest add itskalender/skills
```

</details>

## Reference

**User-invoked** skills run only when you type them (e.g. `/teach-me`). **Model-invoked** skills can also be picked up by the agent on its own when the task fits.

### Learning

Skills that teach me a topic. They write in [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/): short sentences, one meaning per word, no idioms.

**User-invoked**

- **[pitch-me](./skills/learning/pitch-me/SKILL.md)**: Get familiar with a topic fast. A short pitch from zero, for when you need the shape of a topic, not the details.
- **[teach-me](./skills/learning/teach-me/SKILL.md)**: Learn the essentials of a topic from zero, as a structured lesson.

### In progress

Unfinished skills live in [`skills/in-progress/`](./skills/in-progress/README.md). They are public, but the plugin does not ship them.

## Repo layout

```
.claude-plugin/
  marketplace.json   # the "kalender" marketplace, one plugin with source "./"
  plugin.json        # the "kalender-skills" plugin; its "skills" array is the shipped set
skills/
  <bucket>/          # promoted (e.g. learning/): shipped in the plugin
  in-progress/       # beta: not shipped
```

## Developing

Test the plugin from a local checkout without installing it:

```bash
claude --plugin-dir .
```

After editing a skill or a manifest, run `/reload-plugins`. A `--plugin-dir` plugin replaces an installed copy of the same name for that session. Validate before every push:

```bash
claude plugin validate .
```

## License

[MIT](./LICENSE)
