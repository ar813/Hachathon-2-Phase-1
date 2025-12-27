# Data Model: Todo App

**Date**: 2025-12-27

This document defines the data entities for the Todo application, as extracted from the feature specification.

## Entity: Task

Represents a single todo item.

### Attributes
| Name          | Type    | Description                               | Constraints                     |
|---------------|---------|-------------------------------------------|---------------------------------|
| `task_id`     | Integer | A unique identifier for the task.         | Required, Unique, Auto-generated|
| `title`       | String  | A short, descriptive title for the task.  | Required, Not empty             |
| `description` | String  | A more detailed description of the task.  | Required, Can be empty          |
| `status`      | String  | The current status of the task.           | Required, Enum('Incomplete', 'Complete') |

### State Transitions
The `status` attribute can transition as follows:
- `Incomplete` -> `Complete`
- `Complete` -> `Incomplete`

This is triggered by the "Mark Complete/Incomplete" feature. The default status for a new task is `Incomplete`.
