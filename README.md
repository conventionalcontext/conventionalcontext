# Conventional Context

**Keep people aware and in charge of what AI agents build.**

AI coding agents can now write most of a project's code. Conventional Context keeps the people behind the project in control. It records what the project is for, the rules it must follow, and the decisions behind it, in plain Markdown files that anyone can read and review.

> **Status:** early (0.x). Not released yet. See the [changelog](CHANGELOG.md).

## Getting started

This README is a short tutorial that adds Conventional Context to a project, one step at a time. At the end of each step, go on to the next one, or read more first. The same tutorial is on [conventionalcontext.org](https://conventionalcontext.org).

1. [Introduction](#1-introduction)
2. [Why Conventional Context](#2-why-conventional-context)
3. [Set up](#3-set-up)
4. [Add the schema](#4-add-the-schema)
5. [Your first change](#5-your-first-change)
6. [Every change after that](#6-every-change-after-that)
7. [Protect main](#7-protect-main)
8. [Next steps](#8-next-steps)

## 1. Introduction

Conventional Context builds on spec-driven development with OpenSpec. This step explains both in a minute.

**Spec-driven development.** With an AI coding agent, it is easy to ask for a feature and get code back. It is harder to know whether the agent understood what you meant. Spec-driven development (SDD) solves this: you and the agent agree on what to build before any code is written.

**Propose → Review → Apply → Archive**

1. **Propose.** You describe a change. The agent writes a plan: why the change is needed, what the system will do (the *specs*), how it will be built, and a list of tasks.
2. **Review.** You read the plan and correct it. Nothing is built yet.
3. **Apply.** The agent builds the change, one task at a time.
4. **Archive.** The change's specs join the project's specs, which always describe what the system does today.

**OpenSpec.** [OpenSpec](https://github.com/Fission-AI/OpenSpec) is a popular open-source tool for spec-driven development. You run `openspec init` once in your terminal. It adds commands such as `/openspec-propose` to your agent's chat, and keeps the specs and plans as Markdown files in an `openspec/` folder.

**What Conventional Context adds.** OpenSpec records what the system does. It does not record why the project exists, the rules it must follow, or the decisions behind it. Conventional Context adds one step to every OpenSpec change: it writes those down in `docs/context/`, and checks each change against them.

<p>
  <a href="#2-why-conventional-context"><img src="docs/assets/buttons/1-go.svg" alt="I understand SDD with OpenSpec"></a>
  <a href="https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md" target="_blank" rel="noopener"><img src="docs/assets/buttons/1-more.svg" alt="I need to learn more about SDD with OpenSpec"></a>
</p>

## 2. Why Conventional Context

In this step, you learn what problem Conventional Context solves, and how it keeps you in charge.

When agents build a project, the reasons behind it often stay in one person's head, or in an agent's chat history that nobody else can see. Then:

- reviewers cannot check the plan before agents build, or the result after;
- newcomers cannot learn why the project is the way it is;
- the project's documentation shows its code, but not its intent.

Conventional Context keeps people **aware** of what is being built and why, and **in charge** of what gets built.

- **Aware.** What the project is for, its rules, and its decisions are written down in `docs/context/`, where everyone can read them.
- **In charge.** You write that down and review it before any code exists. When a change conflicts with a rule or a decision, the agent stops and asks you. Agents never change the rules without your approval.

The schema guides agents. Your pull requests are what keep people in charge: every change, to the code and to `docs/context/`, needs a person's approval before it merges. You set that up in step 7.

<p>
  <a href="#3-set-up"><img src="docs/assets/buttons/2-go.svg" alt="I understand why it matters"></a>
  <a href="docs/context/" target="_blank" rel="noopener"><img src="docs/assets/buttons/2-more.svg" alt="Show me a real docs/context/"></a>
</p>

## 3. Set up

In this step, you install OpenSpec and set it up in your repository.

The tutorial assumes that you have:

- a git repository on GitHub, or on another host with pull requests and protected branches, where you can change the settings;
- an AI coding agent, such as Claude Code, GitHub Copilot, Codex, or Cursor;
- a terminal on macOS or Linux, or on Windows with WSL2.

Install the OpenSpec command-line tool with [Homebrew](https://brew.sh). Don't have Homebrew yet? Install it first, following [Homebrew's installation guide](https://docs.brew.sh/Installation).

On macOS, Linux, or Windows (WSL2):

```bash
brew install openspec
```

On Windows, run this in your WSL2 terminal (for example, Ubuntu), not in PowerShell. New to WSL2? See [how to install WSL](https://learn.microsoft.com/en-us/windows/wsl/install). To install Homebrew inside WSL2, follow [Homebrew on Linux](https://docs.brew.sh/Homebrew-on-Linux).

**Without Homebrew,** you can install OpenSpec with its install script. It works on macOS, Linux, and WSL2:

```bash
curl -fsSL https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/scripts/binary/install.sh | sh
```

Check that it worked:

```bash
openspec --version
```

You should see a version number.

From the root of your repository, set up OpenSpec for your agent:

```bash
openspec init
```

It asks which agent you use. To skip the question, name it, for example `openspec init --tools claude` or `openspec init --tools github-copilot`. You should now see an `openspec/` folder with a `config.yaml` file inside.

<p>
  <a href="#4-add-the-schema"><img src="docs/assets/buttons/3-go.svg" alt="I have OpenSpec installed"></a>
  <a href="https://github.com/Fission-AI/OpenSpec/blob/main/docs/installation.md" target="_blank" rel="noopener"><img src="docs/assets/buttons/3-more.svg" alt="I need help installing OpenSpec"></a>
</p>

## 4. Add the schema

In this step, you add the Conventional Context schema to your repository, and tell OpenSpec to use it.

A *schema* is the list of steps an agent follows for every change. OpenSpec's default schema is `spec-driven`:

proposal → specs → design → tasks

Conventional Context is the same list with one more step, **context**, after the proposal:

proposal → **context** → specs → design → tasks

From the root of your repository, copy the schema into `openspec/schemas/`:

<!--
   Once v0.1.0 is released:
   ```bash
   mkdir -p openspec/schemas && curl -fsSL \
     https://github.com/conventionalcontext/conventionalcontext/archive/refs/tags/v0.1.0.tar.gz \
     | tar -xz --strip-components=3 -C openspec/schemas \
       conventionalcontext-0.1.0/openspec/schemas/conventional-context
   ```
-->

```bash
mkdir -p openspec/schemas && curl -fsSL \
  https://github.com/conventionalcontext/conventionalcontext/archive/refs/heads/feat/initial-version.tar.gz \
  | tar -xz --strip-components=3 -C openspec/schemas \
    conventionalcontext-feat-initial-version/openspec/schemas/conventional-context
```

Open `openspec/config.yaml` and change the `schema:` line to:

```yaml
schema: conventional-context
```

Check that OpenSpec finds it:

```bash
openspec schema which conventional-context
```

You should see `Source: project`, followed by the path to the schema in your repository.

Commit the schema and the OpenSpec setup, so everyone working on the project uses the same steps:

```bash
git add openspec
git commit -m "chore: use the conventional-context schema"
```

<p>
  <a href="#5-your-first-change"><img src="docs/assets/buttons/4-go.svg" alt="I have added the schema"></a>
  <a href="https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md" target="_blank" rel="noopener"><img src="docs/assets/buttons/4-more.svg" alt="I need to learn more about schemas"></a>
</p>

## 5. Your first change

In this step, your agent writes `docs/context/` with you, and you review it before any code is written.

In your agent's chat (not your terminal), start the first change:

```text
/openspec-propose inception
```

Some agents name the command `/opsx:propose`. Use the one your agent lists.

The agent sees that `docs/context/` does not exist yet. It copies the templates, then asks you, a few questions at a time:

- who the project is for, and what is in and out of scope;
- how well it must work (speed, availability, security, cost);
- which rules it must follow, and why;
- how it will be built, and which words have a special meaning.

Answer what you can. The agent does not guess: a wrong rule is worse than a missing one, so a question you skip stays open.

**On an existing project,** the agent reads the code first and drafts what it can tell: how the project is built, the technology choices already made, and the terms it uses. Each choice it found becomes a decision marked *proposed*. Confirm, correct, or reject each one. Agents follow only the decisions you confirm.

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

<p>
  <a href="#6-every-change-after-that"><img src="docs/assets/buttons/5-go.svg" alt="I have reviewed docs/context/"></a>
  <a href="https://conventionalcontext.org/reference/#the-first-change" target="_blank" rel="noopener"><img src="docs/assets/buttons/5-more.svg" alt="I need to learn more about the first change"></a>
</p>

## 6. Every change after that

In this step, you make an ordinary change, and see the agent check it against your rules and decisions.

In your agent's chat, describe a change, for example:

```text
/openspec-propose add-dark-mode
```

Before the agent writes specs or a design, it adds a `context.md` file to the change. To write it, the agent:

1. Reads only your rules (`constraints.md`) and decisions (`decisions/`).
2. Lists the rules and decisions that apply to this change.
3. Stops and asks you if the change conflicts with one. You choose: change the plan, or change the rule.
4. Lists what the change adds that will still matter later, such as a new decision, rule, or term. Each one becomes a task, so `docs/context/` is updated in the same pull request as the code.

Open `openspec/changes/add-dark-mode/context.md` and read it. If something is missing or wrong, tell the agent before it builds.

When the plan looks right, ask the agent to build it:

```text
/openspec-apply-change
```

Open a pull request. Once it is reviewed and merged, archive the change, so its specs join the project's specs:

```text
/openspec-archive-change
```

<p>
  <a href="#7-protect-main"><img src="docs/assets/buttons/6-go.svg" alt="I understand how changes are checked"></a>
  <a href="https://github.com/Fission-AI/OpenSpec/blob/main/docs/workflows.md" target="_blank" rel="noopener"><img src="docs/assets/buttons/6-more.svg" alt="I need to learn more about OpenSpec workflows"></a>
</p>

## 7. Protect main

In this step, you make sure nothing reaches your `main` branch without a person's approval.

The schema tells agents to check your rules and ask you about conflicts. It cannot force them to. What makes sure a person approves every change is your git host: agents work on a branch and open a pull request, and a protected `main` branch merges nothing until a person has approved it. Git's history then shows who changed what, and why.

On GitHub, open your repository's **Settings**, then **Rules** › **Rulesets**, and add a ruleset for `main` (GitHub also calls this *branch protection*; other hosts have the same idea). Turn on:

| Setting | Why |
|---|---|
| Require a pull request before merging | Nothing reaches `main` without review |
| Require at least one approval, from someone other than the author | An agent, or the person running it, cannot approve its own work |
| Require review from code owners | The right people approve changes to `docs/context/` |
| Block force pushes and deletion | History cannot be rewritten |

Create a `.github/CODEOWNERS` file that names who must review changes to `docs/context/`:

```text
docs/context/  @your-org/maintainers
```

Replace `@your-org/maintainers` with your team or your own username, then commit it through a pull request.

To check it, open a pull request and do not approve it. You should see that GitHub blocks the **Merge** button until a code owner approves.

<p>
  <a href="#8-next-steps"><img src="docs/assets/buttons/7-go.svg" alt="My main branch is protected"></a>
  <a href="https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets" target="_blank" rel="noopener"><img src="docs/assets/buttons/7-more.svg" alt="I need help with GitHub rulesets"></a>
</p>

## 8. Next steps

You now know how to add Conventional Context to a project, write `docs/context/` with your agent, check every change against it, and keep people in charge with a protected `main` branch.

`docs/context/` is plain Markdown in `docs/`, so your documentation site or developer portal shows it with the rest of your documentation. For Backstage, see [examples/techdocs/](examples/techdocs/).

To learn more, see:

- [Reference](https://conventionalcontext.org/reference/): how each step of a change works, how decisions are kept, and common questions.
- [Contribute](https://conventionalcontext.org/contribute/): report what was unclear, or propose a change.
- [OpenSpec documentation](https://github.com/Fission-AI/OpenSpec/tree/main/docs): everything about spec-driven development with OpenSpec.

<p>
  <a href="https://conventionalcontext.org/reference/"><img src="docs/assets/buttons/8-go.svg" alt="Read the Reference"></a>
  <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener"><img src="docs/assets/buttons/8-more.svg" alt="Ask a question on GitHub"></a>
</p>

## History

Conventional Context is the third attempt at the same idea:

1. **HARC** (Human Agentic Readable Context), a framework with a `docs/context/` folder, agent instruction files, and setup scripts.
2. **Conventional Context as a specification**, with its own rules for `docs/context/` and for telling agents to read it.
3. **This version**, a schema for OpenSpec, written for people.

Both earlier versions are kept as git tags for reference: [`archive/harc`](https://github.com/conventionalcontext/conventionalcontext/tree/archive/harc) and [`archive/cc-spec`](https://github.com/conventionalcontext/conventionalcontext/tree/archive/cc-spec).

## Contributing

Issues and pull requests are welcome. See the [contribution guide](docs/website/src/contribute.md).

## License

[MIT](LICENSE)
