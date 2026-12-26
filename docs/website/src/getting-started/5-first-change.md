---
title: Your first change
hide:
  - toc
---

<p class="cc-step">Step 5 of 8</p>

# Your first change

In this step, your agent writes `docs/context/` with you, and you review it before any code is written.

## Start the change

In your agent's chat (not your terminal), start the first change:

```text
/openspec-propose inception
```

Some agents name the command `/opsx:propose`. Use the one your agent lists.

## Answer the agent's questions

The agent sees that `docs/context/` does not exist yet. It copies the templates, then asks you, a few questions at a time:

- who the project is for, and what is in and out of scope;
- how well it must work (speed, availability, security, cost);
- which rules it must follow, and why;
- how it will be built, and which words have a special meaning.

Answer what you can. The agent does not guess: a wrong rule is worse than a missing one, so a question you skip stays open.

**On an existing project,** the agent reads the code first and drafts what it can tell: how the project is built, the technology choices already made, and the terms it uses. Each choice it found becomes a decision marked *proposed*. Confirm, correct, or reject each one. Agents follow only the decisions you confirm.

## Review docs/context/

When the agent is done, you should see a new `docs/context/` folder:

| File | What it tells you |
|---|---|
| `README.md` | What the project is, and where to find the rest |
| `requirements.md` | Why the project exists, who it is for, and how well it must work |
| `constraints.md` | The rules it must follow, and why |
| `architecture.md` | How it is built |
| `decisions/` | What was decided, and why |
| `glossary.md` | What its words mean |
| `roadmap.md` | Where it is heading |

Read each file and correct anything that is wrong. These files are the intent your agents will build from. Then commit them and open a pull request, so someone else can review them too.

<div class="cc-next" markdown>

[I have reviewed docs/context/](6-every-change.md){ .cc-btn .cc-btn--go }
[I need to learn more about the first change](../reference.md#the-first-change){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
