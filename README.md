# Agent Context Research

Install the shared Core context, research context, and research skills into the current project.

## Install

Run from the root of the project where you want the files.

After this pull request is merged, install Research from GitHub with:

    npx.cmd --package="git+https://github.com/AI-Agent-Context/agent-context-research.git#main" -- agent-context-research

To install from this pull request before it is merged, use its branch name:

    npx.cmd --package="git+https://github.com/AI-Agent-Context/agent-context-research.git#install-from-github" -- agent-context-research

Research downloads Core from git+https://github.com/AI-Agent-Context/agent-context-core.git#main, as declared in package.json. Neither package needs to be published on npm.

The command installs GLOBAL_WORKING_CONTEXT.md from Core, RESEARCH_CONTEXT.md, and all Research skills. If an identical Global context already exists, it is reused. A different existing file is left untouched and causes an error.

Requires Node.js ^18.17.0 or >=20.5.0. Use npx.cmd in PowerShell if npx is blocked by script execution policy.

## Portable skills directory

To install skills under skills/ instead of .agents/skills/, append --target portable:

    npx.cmd --package="git+https://github.com/AI-Agent-Context/agent-context-research.git#main" -- agent-context-research --target portable

The context files remain in the project root.

## Existing files

The installer never overwrites project files or skill directories. It reuses GLOBAL_WORKING_CONTEXT.md only when the existing file is identical to Core's copy. A different Global Working Context, an existing RESEARCH_CONTEXT.md, or a directory already present for one of the included skills stops the installation. Resolve the conflict before retrying.

## Install only Core

To install Core user-level instructions by itself, run:

    npx.cmd --package="git+https://github.com/AI-Agent-Context/agent-context-core.git#main" -- agent-context-core

This does not install RESEARCH_CONTEXT.md or Research skills.
