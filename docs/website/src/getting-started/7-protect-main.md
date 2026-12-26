---
title: Protect main
hide:
  - toc
---

<p class="cc-step">Step 7 of 8</p>

# Protect main

In this step, you make sure nothing reaches your `main` branch without a person's approval.

The schema tells agents to check your rules and ask you about conflicts. It cannot force them to. What makes sure a person approves every change is your git host: agents work on a branch and open a pull request, and a protected `main` branch merges nothing until a person has approved it. Git's history then shows who changed what, and why.

## Turn on protection

On GitHub, open your repository's **Settings**, then **Rules** › **Rulesets**, and add a ruleset for `main` (GitHub also calls this *branch protection*; other hosts have the same idea). Turn on:

| Setting | Why |
|---|---|
| Require a pull request before merging | Nothing reaches `main` without review |
| Require at least one approval, from someone other than the author | An agent, or the person running it, cannot approve its own work |
| Require review from code owners | The right people approve changes to `docs/context/` |
| Block force pushes and deletion | History cannot be rewritten |

## Name the reviewers of docs/context/

Create a `.github/CODEOWNERS` file that names who must review changes to `docs/context/`:

```text
docs/context/  @your-org/maintainers
```

Replace `@your-org/maintainers` with your team or your own username, then commit it through a pull request.

## Check it

Open a pull request and do not approve it. You should see that GitHub blocks the **Merge** button until a code owner approves.

<div class="cc-next" markdown>

[My main branch is protected](8-next-steps.md){ .cc-btn .cc-btn--go }
[I need help with GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
