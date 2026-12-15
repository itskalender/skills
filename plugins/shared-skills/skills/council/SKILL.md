---
name: council
description: "Convene a council of independent agents to debate my question and rule on one verdict."
disable-model-invocation: true
---

Convene a **council** on the question I ask: 2–4 subagents each answer it blind through their own **lens**, then critique each other once; you rule as the judge and show the verdict as a page.

## 1. Frame

- Gather context from the conversation. Read project files only when the question is about the current project.
- Work only from facts whose origin you can name: me, the conversation, a file, or a cited source. When a missing fact could change the verdict, ask me for it: at most 3 short questions, in one message. Proceed without facts that cannot change it.
- Choose the lenses: the distinct priorities the question really trades off. Use 2 for a narrow either/or, 3 by default, 4 for many options or stakeholders. Name each lens with one short kebab-case word in the question's language (`maliyet`, `esneklik`, `risk`); the name is the lens's identity everywhere.
- Tell me the lens names and, in one line, why this many.
- Create the folder `<system temp dir>/council/<YYYY-MM-DD>-<slug>/`.

Done when every lens has a name and a one-line focus, and every fact that could change the verdict is known.

## 2. Answer — blind

Spawn one subagent per lens, all in one message so they run in parallel. Each gets the question, the facts with their origins, and its own lens; another lens's answer stays out of its prompt. Prompt:

> You are the `<lens>` lens on a council. Question: … Facts: … Your lens is a priority, not a verdict: answer the whole question with the answer you judge best through it, even if other lenses may agree. Show your reasoning step by step. Every claim that depends on outside facts that change (prices, versions, recent events, benchmarks) needs a web search and its URL beside it; where none is needed, write "No external facts needed." Write `<folder>/<lens>.md` in the question's language with `## Answer` (one line), `## Reasoning`, `## Sources`. Reply with your one-line answer.

Done when every lens file exists. When every lens gives the same answer, skip to step 4.

## 3. Critique — one round

Send each lens agent the paths of the other lens files: SendMessage to the same agent when available, otherwise a fresh agent given its lens and its own answer. Prompt:

> Read the other lenses' answers. For each, give its strongest point (+) and its most serious concrete flaw (−): a wrong claim, missing evidence, an unsourced claim, or an overlooked risk. Reply with them; I file them.

Append each critique to the criticized lens's file, under `## Critiques` → `### from <lens>`. You are the only writer, so files never collide.

Done when every lens file holds a critique from every other lens.

## 4. Rule

Read every lens file and rule as a judge, not a vote counter:

- Weigh each answer by its evidence and by how it held up under critique. Give the **dissent** a full hearing: the minority is often right.
- Verify yourself every contested claim the verdict turns on, and count them.
- Give exactly one verdict. You may combine lenses ("A, with B's caching idea").
- State the confidence, the **basis** (each fact the verdict stands on, with its origin), and the **flip**: which basis change would change the verdict, and to what.

Done when every dispute has a ruling and every reason names its lens and its source.

## 5. Show

1. Write `<folder>/data.json` as specified in [DATA.md](DATA.md). Every summary text is in both Turkish and English.
2. Run `python3 <skill dir>/build.py <folder>/data.json <folder>/index.html` and open `index.html` in the default browser.
3. In chat, write 2–3 lines: the verdict, the confidence, the folder path. Then ask whether to copy the folder to `./council/<slug>/` in the current directory to keep it, since the OS deletes temp files.

## Fallbacks

Use these when the environment lacks a tool (e.g. claude.ai):

- **No subagent tool:** write each lens's answer yourself, one at a time, then the critiques, and set `meta.mode` to `"simulated"`; the page then warns that the lenses were not independent.
- **No file system:** keep lens answers and critiques in the conversation instead of files. Show the page as an HTML artifact: `template.html` with `__COUNCIL_DATA__` replaced by the JSON, every `</` in it written as `<\/`. Skip the copy question.
