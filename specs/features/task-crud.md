# Task CRUD Feature Specification

## Feature: Task CRUD

### Description
This feature allows the user to manage tasks in the todo app. Each task has:
- Title
- Description
- Completed Status (True/False)

### Operations

#### 1. Create Task
- User enters title and description.
- Task is added to memory.

#### 2. Read Task
- Show all tasks with index, title, description, completed status.

#### 3. Update Task
- Select task by index.
- Update title or description.

#### 4. Delete Task
- Select task by index.
- Remove from memory.

#### 5. Toggle Complete
- Select task by index.
- Toggle completed status.

### Notes
- Handle invalid indexes.
- No extra features allowed.
