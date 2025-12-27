---
id: 1
title: Update Constitution for Todo App
stage: constitution
date: 2025-12-27
surface: agent
model: gemini
feature: none
branch: main
user: unknown
command: /sp.constitution ## Phase One – Todo App Rules (English)### 1. Scope & Platform Rules1. The Todo app must run **only in the console (terminal)**.2. Tasks must be stored **only in memory**; using files or databases is not allowed.3. When the app is closed, **all data must be lost automatically**.4. **GUI, web apps, APIs, FastAPI, React**, or any similar technologies are strictly prohibited.### 2. Mandatory Features Rules5. The project will **not be considered complete** without all of the following 5 features:   * Add Task (title + description)   * View Task List (with status)   * Update Task   * Delete Task (by ID)   * Mark Task as Complete / Incomplete### 3. Code Quality Rules6. Python code must be **clean, readable, and well-structured**.7. Writing everything in a **single file is not allowed**.8. A proper folder structure must be followed (`/src`).9. Functions must be **small and focused**.10. Variable and function names must be **meaningful and clear**.### 4. Repository Structure Rules11. The GitHub repository must include the following items:    * Constitution file    * `specs/` history folder (containing all saved specifications)    * `/src` folder (Python source code)    * `README.md` (setup and run instructions)    * `CLAUDE.md` (Claude Code behavior and instructions)12. The `README.md` must be **beginner-friendly**.### 5. Tooling & Dependency Rules13. Only **Claude Code + Spec-Kit Plus** may be used.14. No **extra libraries** may be added without a clear and valid reason.### 6. Execution & Testing Rules15. The application must run and show **real output** in the console.16. Every feature must be **manually tested** via the console.17. If any required feature is missing, the AI must **explicitly state** that the project is incomplete.### 7. Strict Don’ts18. **No over-engineering**.19. **No extra features** beyond the specification.20. **Do not build anything outside the spec**.21. **Do not make assumptions** without clearly documenting them.
labels: [constitution, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/tasks-template.md
 - README.md
 - AGENT.md
tests:
 - none
---

## Prompt

/sp.constitution ## Phase One – Todo App Rules (English)### 1. Scope & Platform Rules1. The Todo app must run **only in the console (terminal)**.2. Tasks must be stored **only in memory**; using files or databases is not allowed.3. When the app is closed, **all data must be lost automatically**.4. **GUI, web apps, APIs, FastAPI, React**, or any similar technologies are strictly prohibited.### 2. Mandatory Features Rules5. The project will **not be considered complete** without all of the following 5 features:   * Add Task (title + description)   * View Task List (with status)   * Update Task   * Delete Task (by ID)   * Mark Task as Complete / Incomplete### 3. Code Quality Rules6. Python code must be **clean, readable, and well-structured**.7. Writing everything in a **single file is not allowed**.8. A proper folder structure must be followed (`/src`).9. Functions must be **small and focused**.10. Variable and function names must be **meaningful and clear**.### 4. Repository Structure Rules11. The GitHub repository must include the following items:    * Constitution file    * `specs/` history folder (containing all saved specifications)    * `/src` folder (Python source code)    * `README.md` (setup and run instructions)    * `CLAUDE.md` (Claude Code behavior and instructions)12. The `README.md` must be **beginner-friendly**.### 5. Tooling & Dependency Rules13. Only **Claude Code + Spec-Kit Plus** may be used.14. No **extra libraries** may be added without a clear and valid reason.### 6. Execution & Testing Rules15. The application must run and show **real output** in the console.16. Every feature must be **manually tested** via the console.17. If any required feature is missing, the AI must **explicitly state** that the project is incomplete.### 7. Strict Don’ts18. **No over-engineering**.19. **No extra features** beyond the specification.20. **Do not build anything outside the spec**.21. **Do not make assumptions** without clearly documenting them.

## Response snapshot

Updated the project constitution and related templates to align with the new 'Todo App' rules.

## Outcome

- ✅ Impact: Project governance and templates are now consistent with the specified rules for the Todo App.
- 🧪 Tests: No tests were run.
- 📁 Files: 5 files were modified: constitution.md, plan-template.md, tasks-template.md, README.md, and AGENT.md (renamed from GEMINI.md).
- 🔁 Next prompts: Suggest running `/sp.specify` to create a feature specification based on the new constitution.
- 🧠 Reflection: Updating the constitution has wide-ranging effects, requiring changes to multiple templates to ensure consistency. The agent should always check for these dependencies.

## Evaluation notes (flywheel)

- Failure modes observed: Initial attempt to get git branch and user failed, likely because this is not a git repository. Used default values.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Verify git repository status earlier in the process.
