---
title: Add the schema
hide:
  - toc
---

<p class="cc-step">Step 4 of 8</p>

# Add the schema

In this step, you add the Conventional Context schema to your repository, and tell OpenSpec to use it.

A *schema* is the list of steps an agent follows for every change. OpenSpec's default schema is `spec-driven`:

<ul class="cc-flow" aria-label="Steps of a change in OpenSpec's spec-driven schema">
  <li>proposal</li><li class="cc-flow__arrow">→</li>
  <li>specs</li><li class="cc-flow__arrow">→</li>
  <li>design</li><li class="cc-flow__arrow">→</li>
  <li>tasks</li>
</ul>

Conventional Context is the same list with one more step, **context**, after the proposal:

<ul class="cc-flow" aria-label="Steps of a change in the conventional-context schema">
  <li>proposal</li><li class="cc-flow__arrow">→</li>
  <li class="cc-flow__here">context</li><li class="cc-flow__arrow">→</li>
  <li>specs</li><li class="cc-flow__arrow">→</li>
  <li>design</li><li class="cc-flow__arrow">→</li>
  <li>tasks</li>
</ul>

## Copy the schema

!!! note "Not released yet"
    Conventional Context is not released yet. This command works once `v0.1.0` is published.

From the root of your repository, copy the schema into `openspec/schemas/`:

```bash
mkdir -p openspec/schemas && curl -fsSL \
  https://github.com/conventionalcontext/conventionalcontext/archive/refs/tags/v0.1.0.tar.gz \
  | tar -xz --strip-components=3 -C openspec/schemas \
    conventionalcontext-0.1.0/openspec/schemas/conventional-context
```

## Use the schema

Open `openspec/config.yaml` and change the `schema:` line to:

```yaml
schema: conventional-context
```

Check that OpenSpec finds it:

```bash
openspec schema which conventional-context
```

You should see `Source: project`, followed by the path to the schema in your repository.

## Commit

Commit the schema and the OpenSpec setup, so everyone working on the project uses the same steps:

```bash
git add openspec
git commit -m "chore: use the conventional-context schema"
```

<div class="cc-next" markdown>

[I have added the schema](5-first-change.md){ .cc-btn .cc-btn--go }
[I need to learn more about schemas](https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
