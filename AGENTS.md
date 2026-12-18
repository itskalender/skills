# AGENTS.md

This repo is one Claude plugin marketplace with one plugin, rooted at the repo itself.

## Buckets

Every skill lives at `skills/<bucket>/<name>/SKILL.md`. A bucket is **promoted** (shipped in the plugin) unless it is `in-progress/`, which holds beta skills: public on purpose, never shipped. A new bucket (e.g. `engineering/`) starts with its first skill.

Keep every `SKILL.md` exactly two levels below `skills/`. The plugin's default scan finds only `skills/<name>/SKILL.md`, and ships whatever it finds there outside the `skills` array. So the `skills` array is the only thing that loads promoted skills.

## Listings

A skill appears in these listings, by bucket:

| Listing                                     | Promoted skill | `in-progress/` skill |
| ------------------------------------------- | -------------- | -------------------- |
| `.claude-plugin/plugin.json` `skills` array | yes            | no                   |
| top-level `README.md`                       | yes            | no                   |
| its bucket's `README.md`                    | yes            | yes                  |

Each README entry links the skill name to its `SKILL.md` and gives a one-line description. Promoted listings group entries under **User-invoked** (`disable-model-invocation: true`, only the human runs it) and **Model-invoked** (the agent may also reach for it). `in-progress/README.md` is a flat list.

When you add, rename, move, promote, or remove a skill or bucket, update the listings in the same change. Done when every `SKILL.md` sits in exactly the listings the table gives its bucket, and every listing entry points at a `SKILL.md` that exists.

## Manifests

`.claude-plugin/plugin.json` is the single source of truth for plugin metadata (description, author, keywords, links). The marketplace entry carries only `name`, `source`, and `category`, because an entry field silently overrides the `plugin.json` value users see. The marketplace is `kalender`; the plugin is `kalender-skills` in both its entry and `plugin.json`.

Both manifests stay unversioned, so every commit is a new version. A `version` string would pin users to the cached copy until someone bumps it.

## Skill frontmatter

Frontmatter uses `name`, `description`, and `disable-model-invocation`. These skills also run in the Claude app, where fields outside the Agent Skills spec (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) can fail to load. `disable-model-invocation` is one such field, so test any new field in the app before shipping it.

## Validate

After touching a manifest, run `claude plugin validate .`; it must pass. Three warnings are expected: the missing `version`, the root `CLAUDE.md` (it serves work on this repo, not plugin context), and the missing icon. Those warnings make `--strict` fail by design, so the plain command is the gate.
