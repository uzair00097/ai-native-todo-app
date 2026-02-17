---
id: 005
title: Agentic Foundation Setup
stage: general
date: 2026-02-18
surface: agent
model: claude-opus-4-6
feature: none
branch: master
user: architect
command: implement-plan
labels: ["agentic-foundation", "agents", "skills", "claude-md"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/auth/skill.md
  - .claude/skills/database/skill.md
  - .claude/skills/backend/skill.md
  - .claude/skills/frontend/skill.md
  - .claude/commands/auth-agent.md
  - .claude/commands/db-agent.md
  - .claude/commands/backend-agent.md
  - .claude/commands/frontend-agent.md
  - CLAUDE.md
tests:
  - manual verification: 17 command files in .claude/commands/
  - manual verification: 4 skill files in .claude/skills/
  - manual verification: CLAUDE.md original content preserved with 3 new sections
  - manual verification: no placeholder text or TODO markers in new files
---

## Prompt

Implement the following plan:

# Plan: Set Up Agentic Foundation

## Context

We've built the full-stack todo app (backend + frontend) but skipped the agentic foundation that was supposed to guide development. The original plan called for agent prompt files, skill files, and an updated CLAUDE.md before implementation. We need to retrofit this foundation now — before starting the next feature (Neon PostgreSQL, Better Auth, etc.).

## What We're Creating (9 new files + 1 edit)

### Task 1: 4 Agent Prompt Files in `.claude/commands/`
### Task 2: 4 Skill Files in `.claude/skills/` (new directory)
### Task 3: Append to CLAUDE.md

## Response snapshot

Created the complete agentic foundation:

1. **4 skill files** in `.claude/skills/` (auth, database, backend, frontend) — technical runbooks referencing actual codebase patterns from `backend/src/todo_api/` and `frontend/src/`
2. **4 agent command files** in `.claude/commands/` (auth-agent, db-agent, backend-agent, frontend-agent) — each with YAML frontmatter, role definition, responsibilities, owned files with explicit boundaries, and approach instructions
3. **3 new sections appended to CLAUDE.md** — Tech Stack Reference table, Agentic Foundation tables (agents + skills + SDD workflow), Cross-Agent Coordination Rules (shared ownership, config, test isolation, PHR/ADR)

All files reference actual existing code patterns. No placeholder text. Auth agent marked as Phase III (not yet active). Sync SQLModel sessions preserved as default.

## Outcome

- ✅ Impact: Establishes agent specialization and skill runbooks for Phase II+ development
- 🧪 Tests: Manual verification — 17 command files, 4 skill files, CLAUDE.md intact with 3 new sections, no placeholders
- 📁 Files: 8 new files created, 1 file edited (CLAUDE.md append-only)
- 🔁 Next prompts: Create branch and commit, then proceed to Neon PostgreSQL or next feature spec
- 🧠 Reflection: Skill files ground agent behavior in actual codebase patterns rather than abstract instructions — this should improve consistency

## Evaluation notes (flywheel)

- Failure modes observed: None — straightforward file creation
- Graders run and results (PASS/FAIL): Manual verification PASS (file counts, no placeholders, original content preserved)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Test agent invocation via slash commands to confirm they load correctly
