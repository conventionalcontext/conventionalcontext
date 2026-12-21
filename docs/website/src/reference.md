---
title: Reference
hide:
  - navigation
---

# Reference

How Conventional Context works, in detail. New to it? Start with [Getting Started](index.md).

## The steps of a change

Conventional Context is a *schema* for [OpenSpec](https://github.com/Fission-AI/OpenSpec): a set of steps an agent follows for every change. It is OpenSpec's standard set of steps with one more, **context**, added after the proposal:

<ul class="cc-flow" aria-label="Steps of a change">
  <li>proposal</li><li class="cc-flow__arrow">→</li>
  <li class="cc-flow__here">context</li><li class="cc-flow__arrow">→</li>
  <li>specs</li><li class="cc-flow__arrow">→</li>
  <li>design</li><li class="cc-flow__arrow">→</li>
  <li>tasks</li>
</ul>

| Step | What the agent writes |
|---|---|
| proposal | Why the change is needed, and what it changes |
| **context** | **Which of your rules and decisions apply, and what the change adds to `docs/context/`** |
| specs | What the system will do, with examples that can be tested |
| design | How it will be built |
| tasks | A checklist the agent works through |

## The first change

When `docs/context/` does not exist yet, the context step:

1. Copies the templates into `docs/context/`.
2. Asks you, a few questions at a time, who the project is for, what is in and out of scope, how well it must work, which rules it must follow and why, how it will be built, and which words have a special meaning. It does not guess: a wrong rule is worse than a missing one.
3. Writes your answers into the files, and records each choice you have already made (language, platform, hosting) as a decision.
4. Asks you to review `docs/context/` before anything is built.

### On an existing project

When the repository already has code, the agent does some homework first:

1. It reads the code and existing docs, and drafts how the project is built, the technology choices already made, and the terms it uses.
2. Each inferred choice becomes a decision marked **proposed**, with "reason not recorded; to confirm".
3. It does not write rules from the code: a pattern the code follows may be an accident. It asks you instead.
4. You confirm, correct, or reject each draft, and answer the same questions as for a new project. Confirmed decisions become **accepted**.

Agents follow only accepted decisions. A proposed decision is shown to you as unconfirmed, never enforced. This first change records intent only; it does not change what the system does.

## Every change after that

When `docs/context/` exists, the context step:

1. Reads only your rules (`constraints.md`) and decisions (`decisions/`).
2. Lists which rules and accepted decisions apply to the change, and asks you about any proposed decision it touches.
3. Stops and asks you if the change conflicts with one: change the plan, or change the rule.
4. Lists what the change adds that will still matter later: a decision, a rule, a term. Each becomes a task, so it lands in the same pull request as the code.

## Pull requests keep people in charge

The schema guides agents. Your **GitOps workflow** is what makes sure a person approves every change, to the code and to `docs/context/`:

- Agents work on a branch and open a pull request. They never change `main` directly.
- A protected `main` branch merges nothing until a person has approved it.
- Git's history records who changed what, and why.

Settings to turn on for `main` (GitHub calls this a *ruleset* or *branch protection*; other hosts have the same idea):

| Setting | Why |
|---|---|
| Require a pull request before merging | Nothing reaches `main` without review |
| Require at least one approval, from someone other than the author | An agent, or the person running it, cannot approve its own work |
| Require review from code owners (a `CODEOWNERS` file) | The right people approve changes to `docs/context/` |
| Block force pushes and deletion | History cannot be rewritten |

## Decisions

Each decision is one file in `docs/context/decisions/`. When a decision changes, the old version moves to `decisions/archive/` and the file is updated in place. So `decisions/` always shows what holds today, and earlier versions are one click away.

## Publishing

`docs/context/` is plain Markdown in `docs/`, so any documentation site or developer portal can show it. For Backstage, the repository has an [example](https://github.com/conventionalcontext/conventionalcontext/tree/main/examples/techdocs).

## What is in docs/context/

| File | What it tells you |
|---|---|
| `README.md` | What the project is, and where to find the rest |
| `requirements.md` | Why the project exists, who it is for, and how well it must work |
| `constraints.md` | The rules it must follow, and why |
| `architecture.md` | How it is built |
| `decisions/` | What was decided, and why |
| `glossary.md` | What its words mean |
| `roadmap.md` | Where it is heading |

What the system *does* stays in OpenSpec's specs (`openspec/specs/`). Nothing is written twice.

## FAQ

??? question "Do agents read all of docs/context/?"
    No. Studies found that giving agents general project overviews does not improve their work and adds cost ([Gloaguen et al., 2026](https://arxiv.org/abs/2602.11988)). So agents read only your rules and decisions, and only when they plan a change. The rest of `docs/context/` is written for people.

??? question "Do I need OpenSpec?"
    Yes. Conventional Context adds to OpenSpec rather than replacing it. Versions for other tools (Spec Kit, Kiro) are on the roadmap.

??? question "Can I use it on an existing project?"
    Yes. The agent drafts what the code shows (how it is built, the technology choices already made, the terms it uses) and marks each choice as *proposed*. You confirm or correct each one, and add what the code cannot show: who it is for, what is out of scope, and the rules it must follow. Agents only follow decisions you have confirmed.

??? question "Does it guarantee that agents follow the rules?"
    Not on its own. Agents are instructed to check the rules and ask you about conflicts. The guarantee comes from your GitOps workflow: agents work in pull requests, and a protected `main` branch merges nothing a person has not approved.
