---
title: Why Conventional Context
hide:
  - toc
---

<p class="cc-step">Step 2 of 8</p>

# Why Conventional Context

In this step, you learn what problem Conventional Context solves, and how it keeps you in charge.

## The problem

When agents build a project, the reasons behind it often stay in one person's head, or in an agent's chat history that nobody else can see. Then:

- reviewers cannot check the plan before agents build, or the result after;
- newcomers cannot learn why the project is the way it is;
- the project's documentation shows its code, but not its intent.

## Aware and in charge

Conventional Context keeps people **aware** of what is being built and why, and **in charge** of what gets built.

- **Aware.** What the project is for, its rules, and its decisions are written down in `docs/context/`, where everyone can read them.
- **In charge.** You write that down and review it before any code exists. When a change conflicts with a rule or a decision, the agent stops and asks you. Agents never change the rules without your approval.

The schema guides agents. Your pull requests are what keep people in charge: every change, to the code and to `docs/context/`, needs a person's approval before it merges. You set that up in step 7.

## Where it fits

Building with agents goes through the same stages as any software project. Conventional Context covers the first one, and every later stage is checked against it:

<ul class="cc-flow" aria-label="Stages of agentic development">
  <li class="cc-flow__here">Intent</li><li class="cc-flow__arrow">→</li>
  <li>Spec</li><li class="cc-flow__arrow">→</li>
  <li>Plan</li><li class="cc-flow__arrow">→</li>
  <li>Build</li><li class="cc-flow__arrow">→</li>
  <li>Test</li><li class="cc-flow__arrow">→</li>
  <li>Deploy</li>
</ul>

<div class="cc-next" markdown>

[I understand why it matters](3-set-up.md){ .cc-btn .cc-btn--go }
[Show me a real docs/context/](https://github.com/conventionalcontext/conventionalcontext/tree/main/docs/context){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
