---
title: Set up
hide:
  - toc
---

<p class="cc-step">Step 3 of 8</p>

# Set up

In this step, you install OpenSpec and set it up in your repository.

## Before you start

The tutorial assumes that you have:

- a git repository on GitHub, or on another host with pull requests and protected branches, where you can change the settings;
- an AI coding agent, such as Claude Code, GitHub Copilot, Codex, or Cursor;
- a terminal on macOS or Linux, or on Windows with WSL2.

## Install OpenSpec

Install the OpenSpec command-line tool with [Homebrew](https://brew.sh). Don't have Homebrew yet? Install it first, following [Homebrew's installation guide](https://docs.brew.sh/Installation).

=== "macOS and Linux"

    ```bash
    brew install openspec
    ```

=== "Windows (WSL2)"

    Run this in your WSL2 terminal (for example, Ubuntu), not in PowerShell. New to WSL2? See [how to install WSL](https://learn.microsoft.com/en-us/windows/wsl/install). To install Homebrew inside WSL2, follow [Homebrew on Linux](https://docs.brew.sh/Homebrew-on-Linux).

    ```bash
    brew install openspec
    ```

### Without Homebrew

You can also install OpenSpec with its install script. It works on macOS, Linux, and WSL2:

```bash
curl -fsSL https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/scripts/binary/install.sh | sh
```

### Check that it worked

Run:

```bash
openspec --version
```

You should see a version number.

## Set up OpenSpec in your repository

From the root of your repository, set up OpenSpec for your agent:

```bash
openspec init
```

It asks which agent you use. To skip the question, name it, for example `openspec init --tools claude` or `openspec init --tools github-copilot`.

You should now see an `openspec/` folder with a `config.yaml` file inside.

<div class="cc-next" markdown>

[I have OpenSpec installed](4-add-the-schema.md){ .cc-btn .cc-btn--go }
[I need help installing OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/installation.md){ .cc-btn .cc-btn--more target="_blank" rel="noopener" }

</div>

<p class="cc-help">Stuck? <a href="https://github.com/conventionalcontext/conventionalcontext/issues" target="_blank" rel="noopener">Ask in GitHub issues</a>.</p>
