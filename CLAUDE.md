# CLAUDE.md

This file provides guidance for AI assistants (Claude Code and similar tools) working in this repository.

## Repository Overview

**Name:** claude-code-test
**Purpose:** A test/demo repository for the Claude Code GitHub App and CLI.

This repository serves as a sandbox for exploring and verifying Claude Code's integration with GitHub — including automated branch creation, pull request workflows, and AI-assisted code generation.

## Repository Structure

```
claude-code-test/
├── README.md       # Brief project description
└── CLAUDE.md       # This file — AI assistant guidance
```

There is currently no application source code. The repository is intentionally minimal as a test fixture.

## Development Workflow

### Branching Convention

- Feature branches created by Claude follow the pattern: `claude/<short-description>-<session-id>`
- The default/main branch is `master`
- Never push directly to `master`; always work on a feature branch and open a pull request

### Making Changes

1. Confirm you are on the correct feature branch before making edits
2. Make focused, well-described commits
3. Push with `git push -u origin <branch-name>`
4. Open a pull request targeting `master` when the work is complete

### Commit Messages

Write clear, imperative-style commit messages:
- Good: `Add CLAUDE.md with repository guidance`
- Avoid: `updated stuff`, `WIP`, `fix`

## Git Conventions

- Keep commits atomic (one logical change per commit)
- Do not amend published commits; create new ones instead
- Do not force-push to shared branches without explicit approval

## Working with Claude Code

This repository is used to test the Claude Code GitHub App. Key behaviors to be aware of:

- Claude operates on branches prefixed with `claude/`
- Claude will commit and push changes as instructed by issue or PR task descriptions
- Claude should not push to `master` or any branch not explicitly assigned to it

## Adding Code to This Repository

If this repository grows into an actual project, update this file to include:

- Language and framework details
- How to install dependencies
- How to run tests (`npm test`, `pytest`, `cargo test`, etc.)
- How to build the project
- Linting and formatting commands
- Environment variable requirements (`.env.example`)
- CI/CD pipeline overview
