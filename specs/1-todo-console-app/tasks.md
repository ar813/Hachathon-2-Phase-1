# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `specs/1-todo-console-app/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup (Shared Infrastructure)
**Purpose**: Project initialization and basic structure.

- [x] T001 Create project file structure as defined in `plan.md`: `src/main.py`, `src/todo/__init__.py`, `src/todo/task.py`, `src/todo/task_manager.py`, and `tests/unit/test_task_manager.py`.

---

## Phase 2: Foundational (Blocking Prerequisites)
**Purpose**: Core data model that MUST be complete before any feature can be implemented.

- [x] T002 Implement the `Task` data class in `src/todo/task.py` with attributes `task_id`, `title`, `description`, and `status` as defined in `data-model.md`.

---

## Phase 3: User Stories 1, 2 & 5 - Core Task Management (P1) 🎯 MVP
**Goal**: Implement the minimum viable product: adding, viewing, and changing task status.
**Independent Test**: User can add a task, view it in the list, mark it as complete, and see the status change.

### Implementation
- [x] T003 [P] [US1,US2,US5] In `src/todo/task_manager.py`, implement the `TaskManager` class. It should initialize with an empty list for tasks and a counter for task IDs.
- [x] T004 [P] [US1] In `TaskManager`, implement the `add_task(self, title: str, description: str) -> Task` method. It should create a new `Task` object with a unique ID and 'Incomplete' status, add it to the internal list, and return the new task.
- [x] T005 [P] [US2] In `TaskManager`, implement the `get_all_tasks(self) -> list[Task]` method to return the list of all tasks.
- [x] T006 [P] [US5] In `TaskManager`, implement the `toggle_task_status(self, task_id: int) -> Task | None` method. It should find the task by ID and flip its status. It should return the updated task or `None` if not found.
- [x] T007 [P] [US5] In `TaskManager`, add helper method `find_task_by_id(self, task_id: int) -> Task | None`.
- [x] T008 [US1,US2,US5] In `src/main.py`, implement the main CLI menu loop. It should display options for Add, View, Mark Status, and Exit.
- [x] T009 [US1] In `src/main.py`, connect the 'Add Task' menu option to call `task_manager.add_task` and print a success message.
- [x] T010 [US2] In `src/main.py`, connect the 'View Tasks' menu option to call `task_manager.get_all_tasks` and display the formatted list of tasks.
- [x] T011 [US5] In `src/main.py`, connect the 'Mark Task as Complete/Incomplete' menu option to call `task_manager.toggle_task_status` and show the result.

**Checkpoint**: At this point, the core MVP is functional.

---

## Phase 4: User Story 3 - Update Task (P2)
**Goal**: Allow users to edit existing tasks.
**Independent Test**: User can add a task, update its title/description, and see the changes in the view.

### Implementation
- [x] T012 [US3] In `TaskManager` (`src/todo/task_manager.py`), implement the `update_task(self, task_id: int, title: str, description: str) -> Task | None` method. It should find the task by ID and update its attributes.
- [x] T013 [US3] In `src/main.py`, add the 'Update Task' option to the menu and connect it to call `task_manager.update_task`.

---

## Phase 5: User Story 4 - Delete Task (P2)
**Goal**: Allow users to remove tasks.
**Independent Test**: User can add a task, delete it, and confirm it's gone from the view.

### Implementation
- [x] T014 [US4] In `TaskManager` (`src/todo/task_manager.py`), implement the `delete_task(self, task_id: int) -> bool` method. It should remove the task by ID. Return `True` on success, `False` if not found.
- [x] T015 [US4] In `src/main.py`, add the 'Delete Task' option to the menu and connect it to call `task_manager.delete_task`.

---

## Phase 6: Polish & Cross-Cutting Concerns
**Purpose**: Final improvements for robustness and user experience.

- [x] T016 In `src/main.py`, add robust input validation for all user inputs (e.g., menu choices, task IDs). Handle errors gracefully.
- [x] T017 In `src/main.py`, refine the display format for the task list to be clean and readable, especially for empty lists.
- [x] T018 In `README.md`, add detailed instructions on how to run and use the application.

---

## Dependencies & Execution Order

- **Phase 1 & 2** must be completed first.
- **Phase 3 (MVP)** can be completed to have a working, testable application.
- **Phases 4 and 5** can be worked on after Phase 3.
- **Phase 6** is the final polish.
