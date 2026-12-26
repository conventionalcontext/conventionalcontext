---
title: Getting Started
template: home.html
hide:
  - toc
---

<p class="cc-step">Step 1 of 8</p>

# Getting started with Conventional Context { #getting-started }

This tutorial adds Conventional Context to a project, one short step at a time. Each step fits on one page. At the end of each step, go on to the next one, or open more detail in a new tab first.

## Introduction

Conventional Context builds on spec-driven development with OpenSpec. This step explains both in a minute.

### Spec-driven development

With an AI coding agent, it is easy to ask for a feature and get code back. It is harder to know whether the agent understood what you meant. **Spec-driven development** (SDD) solves this: you and the agent agree on what to build before any code is written.

<ul class="cc-flow" aria-label="Spec-driven development">
  <li>Propose</li><li class="cc-flow__arrow">→</li>
  <li>Review</li><li class="cc-flow__arrow">→</li>
  <li>Apply</li><li class="cc-flow__arrow">→</li>
  <li>Archive</li>
</ul>

1. **Propose.** You describe a change. The agent writes a plan: why the change is needed, what the system will do (the *specs*), how it will be built, and a list of tasks.
2. **Review.** You read the plan and correct it. Nothing is built yet.
3. **Apply.** The agent builds the change, one task at a time.
4. **Archive.** The change's specs join the project's specs, which always describe what the system does today.

### OpenSpec

[OpenSpec](https://github.com/Fission-AI/OpenSpec) is a popular open-source tool for spec-driven development. You run `openspec init` once in your terminal. It adds commands such as `/openspec-propose` to your agent's chat, and keeps the specs and plans as Markdown files in an `openspec/` folder.

### What Conventional Context adds

OpenSpec records what the system does. It does not record why the project exists, the rules it must follow, or the decisions behind it. Conventional Context adds one step to every OpenSpec change: it writes those down in `docs/context/`, and checks each change against them.

<div class="cc-next" markdown>

[I understand SDD with OpenSpec](getting-started/2-why.md){ .cc-btn .cc-btn--go }
[I need to learn more about SDD with OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
