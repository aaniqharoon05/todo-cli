# Data Model: Todo CLI Application

## Entities

### Task
- **Description**: Represents a single todo item.
- **Fields**:
    - `id`: Unique identifier (integer)
    - `title`: A brief summary of the task (string)
    - `description`: Optional detailed information about the task (string)
    - `status`: Current state of the task (string, e.g., "pending", "complete")

## Relationships

- No explicit relationships between entities in this single-entity model.

## Validation Rules

- `title`: Must not be empty (FR-011).
- `id`: Must be a valid integer and correspond to an existing task for update, delete, and mark complete operations (FR-010).

## State Transitions

- A `Task`'s `status` can transition from "pending" to "complete" and vice-versa (FR-007).