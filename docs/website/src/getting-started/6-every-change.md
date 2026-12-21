---
title: Every change after that
hide:
  - toc
---

<p class="cc-step">Step 6 of 8</p>

# Every change after that

In this step, you make an ordinary change, and see the agent check it against your rules and decisions.

## Propose a change

In your agent's chat, describe a change, for example:

```text
/openspec-propose add-dark-mode
```

## See the check

Before the agent writes specs or a design, it adds a `context.md` file to the change. To write it, the agent:

1. Reads only your rules (`constraints.md`) and decisions (`decisions/`).
2. Lists the rules and decisions that apply to this change.
3. Stops and asks you if the change conflicts with one. You choose: change the plan, or change the rule.
4. Lists what the change adds that will still matter later, such as a new decision, rule, or term. Each one becomes a task, so `docs/context/` is updated in the same pull request as the code.

Open `openspec/changes/add-dark-mode/context.md` and read it. If something is missing or wrong, tell the agent before it builds.

## Build, review, and archive

When the plan looks right, ask the agent to build it:

```text
/openspec-apply-change
```

Open a pull request. Once it is reviewed and merged, archive the change, so its specs join the project's specs:

```text
/openspec-archive-change
```

<div class="cc-next" markdown>

[I understand how changes are checked](7-protect-main.md){ .cc-btn .cc-btn--go }
[I need to learn more about OpenSpec workflows](https://github.com/Fission-AI/OpenSpec/blob/main/docs/workflows.md){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
