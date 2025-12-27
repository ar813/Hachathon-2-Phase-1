<!--
    Sync Impact Report:
    - Version change: 1.0.0 -> 2.0.0
    - List of modified principles: All principles replaced.
    - Added sections: All sections replaced.
    - Removed sections: All old sections removed.
    - Templates requiring updates:
        - ⚠ .specify/templates/plan-template.md - Requires review to align with new principles.
        - ⚠ .specify/templates/spec-template.md - Requires review to align with new principles.
        - ⚠ .specify/templates/tasks-template.md - Requires review to align with new principles.
    - Follow-up TODOs:
        - TODO(RATIFICATION_DATE): Set initial ratification date.
-->
# Phase One – Todo App Constitution

This document outlines the fundamental rules and principles for the "Phase One – Todo App" project. Adherence to this constitution is mandatory for all development activities.

## Core Principles

### 1. Scope & Platform Rules
1. The Todo app must run **only in the console (terminal)**.
2. Tasks must be stored **only in memory**; using files or databases is not allowed.
3. When the app is closed, **all data must be lost automatically**.
4. **GUI, web apps, APIs, FastAPI, React**, or any similar technologies are strictly prohibited.

### 2. Mandatory Features Rules
5. The project will **not be considered complete** without all of the following 5 features:
   * Add Task (title + description)
   * View Task List (with status)
   * Update Task
   * Delete Task (by ID)
   * Mark Task as Complete / Incomplete

### 3. Code Quality Rules
6. Python code must be **clean, readable, and well-structured**.
7. Writing everything in a **single file is not allowed**.
8. A proper folder structure must be followed (`/src`).
9. Functions must be **small and focused**.
10. Variable and function names must be **meaningful and clear**.

### 4. Repository Structure Rules
11. The GitHub repository must include the following items:
    * Constitution file
    * `specs/` history folder (containing all saved specifications)
    * `/src` folder (Python source code)
    * `README.md` (setup and run instructions)
    * `AGENT.md` (Agent behavior and instructions)
12. The `README.md` must be **beginner-friendly**.

### 5. Tooling & Dependency Rules
13. Only **this agent and Spec-Kit Plus** may be used.
14. No **extra libraries** may be added without a clear and valid reason.

### 6. Execution & Testing Rules
15. The application must run and show **real output** in the console.
16. Every feature must be **manually tested** via the console.
17. If any required feature is missing, the AI must **explicitly state** that the project is incomplete.

### 7. Strict Don’ts
18. **No over-engineering**.
19. **No extra features** beyond the specification.
20. **Do not build anything outside the spec**.
21. **Do not make assumptions** without clearly documenting them.

## Governance

All development and reviews must verify compliance with this constitution.

**Version**: 2.0.0 | **Ratified**: TODO(RATIFICATION_DATE): Set initial ratification date. | **Last Amended**: 2025-12-27
