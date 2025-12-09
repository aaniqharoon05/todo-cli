# CLI Contracts: Todo CLI Application

This document outlines the command-line interface (CLI) commands and their expected interactions based on the functional requirements.

## Commands

### 1. Add Task
- **Description**: Allows users to add a new task with a title and an optional description.
- **Input**:
    - `title` (string, required): The title of the task.
    - `description` (string, optional): A detailed description of the task.
- **Output**: Confirmation message with the newly assigned task ID. Error message if the title is empty.
- **Example Interaction**:
    ```
    > Choose an option: Add
    > Enter task title: Buy groceries
    > Enter task description (optional): Milk, eggs, bread
    Task 'Buy groceries' (ID: 1) added.
    ```

### 2. List Tasks
- **Description**: Displays a list of all tasks, including their unique ID, title, description, and status.
- **Input**: None.
- **Output**: Formatted list of tasks. Message indicating no tasks if the list is empty.
- **Example Interaction**:
    ```
    > Choose an option: List
    ID | Title         | Description   | Status
    ---|---------------|---------------|--------
    1  | Buy groceries | Milk, eggs... | pending
    2  | Pay bills     | N/A           | complete
    ```

### 3. Mark Task (Complete/Incomplete)
- **Description**: Allows users to change the status of a task (complete or incomplete) using its ID.
- **Input**:
    - `id` (integer, required): The unique identifier of the task.
    - `status` (string, required): The new status, either "complete" or "incomplete".
- **Output**: Confirmation message of status change. Error message if ID is invalid or status is invalid.
- **Example Interaction**:
    ```
    > Choose an option: Mark Complete
    > Enter task ID: 1
    Task ID 1 marked as complete.
    ```

### 4. Delete Task
- **Description**: Allows users to delete a task using its unique ID.
- **Input**:
    - `id` (integer, required): The unique identifier of the task to delete.
- **Output**: Confirmation message of task deletion. Error message if ID is invalid.
- **Example Interaction**:
    ```
    > Choose an option: Delete
    > Enter task ID: 2
    Task ID 2 deleted.
    ```

### 5. Update Task
- **Description**: Allows users to update the title and/or description of an existing task using its ID.
- **Input**:
    - `id` (integer, required): The unique identifier of the task to update.
    - `new_title` (string, optional): The new title for the task.
    - `new_description` (string, optional): The new description for the task.
- **Output**: Confirmation message of task update. Error message if ID is invalid or new title is empty.
- **Example Interaction**:
    ```
    > Choose an option: Update
    > Enter task ID: 1
    > Enter new title (leave blank to keep current): Buy veggies
    > Enter new description (leave blank to keep current): Carrots, potatoes
    Task ID 1 updated.
    ```

### 6. Quit Application
- **Description**: Allows users to gracefully exit the application.
- **Input**: None.
- **Output**: A one-line goodbye message.
- **Example Interaction**:
    ```
    > Choose an option: Quit
    Goodbye!
    ```