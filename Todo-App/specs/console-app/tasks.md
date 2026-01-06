# Tasks: Console App (Phase I)

**Feature**: Console App
**Phase**: Phase I
**Status**: Ready for Implementation
**Created**: 2026-01-05

## Phase 1: Setup (Project Initialization)

**Story Goal**: Initialize project structure and development environment for Phase I console application

**Independent Test Criteria**:
- Can run `python src/main.py` and see the main menu displayed
- All source files exist in correct directory structure
- No import errors when running the application

**Implementation Tasks**:
- [ ] T001 Create `src/` directory for source code
- [ ] T002 [P] Create `src/task_model.py` file for Task entity
- [ ] T003 [P] Create `src/task_store.py` file for TaskStore class
- [ ] T004 [P] Create `src/cli.py` file for CLI interface
- [ ] T005 [P] Create `src/utils.py` file for validation and formatting utilities
- [ ] T006 [P] Create `src/main.py` entry point file with main() function

---

## Phase 2: Foundational (Core Models and Storage)

**Story Goal**: Implement core data models and in-memory storage system that serves as the foundation for all user stories

**Independent Test Criteria**:
- Can import Task model and create task objects in Python REPL
- Can import TaskStore and perform basic CRUD operations (create, retrieve, update, delete)
- Auto-generated task IDs increment correctly (1, 2, 3...)
- All model methods work correctly (get_status_indicator, is_complete, mark_complete, mark_incomplete)

**Implementation Tasks**:
- [ ] T007 Implement Task dataclass in `src/task_model.py` with fields: id, title, description, status, created_at
- [ ] T008 Add `get_status_indicator()` method to Task model returning "✓" for completed, "○" for pending
- [ ] T009 Add `is_complete()` method to Task model returning True if status is "completed"
- [ ] T010 Add `mark_complete()` method to Task model setting status to "completed"
- [ ] T011 Add `mark_incomplete()` method to Task model setting status to "pending"
- [ ] T012 Add `__post_init__()` to Task model to validate status and set created_at timestamp
- [ ] T013 Implement TaskStore class in `src/task_store.py` with __init__ creating empty dict and next_id counter
- [ ] T014 Add `_generate_id()` private method to TaskStore returning next ID and incrementing counter
- [ ] T015 Implement `add_task(title, description)` method in TaskStore creating and storing Task, returning it
- [ ] T016 Implement `get_task(id)` method in TaskStore returning Task or None if not found
- [ ] T017 Implement `update_task(id, title, description)` in TaskStore updating only provided fields, returning bool
- [ ] T018 Implement `delete_task(id)` method in TaskStore removing task if exists, returning bool
- [ ] T019 Implement `mark_complete(id)` in TaskStore calling task.mark_complete(), returning bool
- [ ] T020 Implement `mark_incomplete(id)` in TaskStore calling task.mark_incomplete(), returning bool
- [ ] T021 Implement `list_tasks()` in TaskStore returning list of all tasks sorted by id
- [ ] T022 Implement `clear_all()` in TaskStore removing all tasks and resetting next_id to 1
- [ ] T023 Implement `is_empty()` in TaskStore returning True if no tasks exist
- [ ] T024 Implement `count()` in TaskStore returning total number of tasks

---

## Phase 3: User Story 1 - Basic Task Creation (Priority: P1)

**Story Goal**: Users can create tasks with titles and optional descriptions through the CLI

**Independent Test Criteria**:
- User can select option 1 from menu and create a task with title only
- User can create a task with title and description
- Empty title displays error "Task title cannot be empty" and returns to menu
- Whitespace-only title displays error and returns to menu
- Created task appears in task list with correct ID, title, description, status, and timestamp

**Implementation Tasks**:
- [ ] T025 [US1] Implement `validate_title(title)` in `src/utils.py` returning (is_valid, error_message)
- [ ] T026 [US1] Implement `validate_description(description)` in `src/utils.py` returning (is_valid, error_message)
- [ ] T027 [US1] Implement `handle_create_task(store)` in `src/cli.py` with title input prompt
- [ ] T028 [US1] Add title validation call in handle_create_task with error display if invalid
- [ ] T029 [US1] Add description input prompt (optional) in handle_create_task
- [ ] T030 [US1] Add description validation call in handle_create_task with error display if invalid
- [ ] T031 [US1] Call store.add_task() in handle_create_task with validated inputs
- [ ] T032 [US1] Display success message with task ID in handle_create_task
- [ ] T033 [US1] Add brief pause after task creation for readability in handle_create_task
- [ ] T034 [US1] Add error handling (try-catch) around handle_create_task for unexpected errors
- [ ] T035 [US1] Register handle_create_task in CLI menu router for option 1

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Story Goal**: Users can view all tasks with status indicators and timestamps

**Independent Test Criteria**:
- User can select option 2 and see formatted list of all tasks
- Empty task list displays "No tasks found. Create your first task to get started!"
- Task list shows ID, title, description, status indicator (✓/○), and creation timestamp
- Status indicators display correctly (✓ for completed, ○ for pending)
- Total task count displayed at bottom of list

**Implementation Tasks**:
- [ ] T036 [P] [US2] Implement `format_task_display(task)` in `src/utils.py` returning formatted task string
- [ ] T037 [P] [US2] Implement `display_tasks(tasks)` in `src/cli.py` showing formatted task list
- [ ] T038 [US2] Add check for empty task list in display_tasks showing friendly message
- [ ] T039 [US2] Add header "=== Your Tasks ===" to display_tasks
- [ ] T040 [US2] Add status indicator display (✓ or ○) using task.get_status_indicator()
- [ ] T041 [US2] Add description display in display_tasks (handle empty description)
- [ ] T042 [US2] Add creation timestamp display in display_tasks
- [ ] T043 [US2] Add footer with task count in display_tasks (X completed, Y pending)
- [ ] T044 [US2] Implement `handle_view_tasks(store)` in `src/cli.py` calling store.list_tasks()
- [ ] T045 [US2] Call display_tasks() in handle_view_tasks with task list
- [ ] T046 [US2] Add error handling (try-catch) around handle_view_tasks for unexpected errors
- [ ] T047 [US2] Register handle_view_tasks in CLI menu router for option 2

---

## Phase 5: User Story 3 - Update Existing Task (Priority: P1)

**Story Goal**: Users can update task titles and/or descriptions

**Independent Test Criteria**:
- User can update task title only (keep current description)
- User can update task description only (keep current title)
- User can update both title and description
- Empty new title displays error and doesn't modify task
- Non-existent task ID displays "Task not found with ID: X" error
- Updated task persists with correct values

**Implementation Tasks**:
- [ ] T048 [US3] Implement `handle_update_task(store)` in `src/cli.py` with ID input prompt
- [ ] T049 [US3] Implement `validate_task_id(id_str)` in `src/utils.py` returning (id, error_message)
- [ ] T050 [US3] Add ID validation call in handle_update_task with error display if invalid
- [ ] T051 [US3] Add task existence check using store.get_task() in handle_update_task
- [ ] T052 [US3] Add "task not found" error display in handle_update_task if ID doesn't exist
- [ ] T053 [US3] Add new title input prompt in handle_update_task (optional, press Enter to skip)
- [ ] T054 [US3] Add title validation in handle_update_task if title provided
- [ ] T055 [US3] Add new description input prompt in handle_update_task (optional)
- [ ] T056 [US3] Add description validation in handle_update_task if description provided
- [ ] T057 [US3] Call store.update_task() in handle_update_task with only provided fields
- [ ] T058 [US3] Display "✓ Task updated successfully!" in handle_update_task
- [ ] T059 [US3] Add error handling (try-catch) around handle_update_task for unexpected errors
- [ ] T060 [US3] Register handle_update_task in CLI menu router for option 3

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Story Goal**: Users can delete tasks by ID with confirmation

**Independent Test Criteria**:
- User can delete existing task after confirmation prompt
- Deleting last task displays "No tasks found" message in task list
- Non-existent task ID displays "Task not found with ID: X" error
- Confirmation prompt accepts "y"/"n" (case-insensitive)
- User can cancel deletion with "n"
- Deleted task no longer appears in task list

**Implementation Tasks**:
- [ ] T061 [US4] Implement `handle_delete_task(store)` in `src/cli.py` with ID input prompt
- [ ] T062 [US4] Add ID validation call in handle_delete_task using validate_task_id()
- [ ] T063 [US4] Add task existence check using store.get_task() in handle_delete_task
- [ ] T064 [US4] Add "task not found" error display in handle_delete_task if ID doesn't exist
- [ ] T065 [US4] Add confirmation prompt in handle_delete_task: "Are you sure you want to delete task {id}? (y/n):"
- [ ] T066 [US4] Add confirmation input validation (accept y/Y, n/N) in handle_delete_task
- [ ] T067 [US4] Call store.delete_task() in handle_delete_task if confirmed
- [ ] T068 [US4] Display "✓ Task deleted successfully!" in handle_delete_task
- [ ] T069 [US4] Add "Operation cancelled" message in handle_delete_task if not confirmed
- [ ] T070 [US4] Add error handling (try-catch) around handle_delete_task for unexpected errors
- [ ] T071 [US4] Register handle_delete_task in CLI menu router for option 4

---

## Phase 7: User Story 5 - Mark Task as Complete (Priority: P1)

**Story Goal**: Users can mark tasks as completed

**Independent Test Criteria**:
- User can mark pending task as complete
- Status indicator changes from ○ to ✓ in task list
- Marking already completed task stays completed (idempotent)
- Non-existent task ID displays "Task not found with ID: X" error
- Display "✓ Task marked as complete!" success message

**Implementation Tasks**:
- [ ] T072 [US5] Implement `handle_mark_complete(store)` in `src/cli.py` with ID input prompt
- [ ] T073 [US5] Add ID validation call in handle_mark_complete using validate_task_id()
- [ ] T074 [US5] Add task existence check using store.get_task() in handle_mark_complete
- [ ] T075 [US5] Add "task not found" error display in handle_mark_complete if ID doesn't exist
- [ ] T076 [US5] Call store.mark_complete() in handle_mark_complete
- [ ] T077 [US5] Display "✓ Task marked as complete!" success message in handle_mark_complete
- [ ] T078 [US5] Add error handling (try-catch) around handle_mark_complete for unexpected errors
- [ ] T079 [US5] Register handle_mark_complete in CLI menu router for option 5

---

## Phase 8: User Story 6 - Mark Task as Incomplete (Priority: P2)

**Story Goal**: Users can mark completed tasks as pending (reactivate)

**Independent Test Criteria**:
- User can mark completed task as incomplete/pending
- Status indicator changes from ✓ to ○ in task list
- Marking already pending task stays pending (idempotent)
- Non-existent task ID displays "Task not found with ID: X" error
- Display "✓ Task marked as incomplete!" success message

**Implementation Tasks**:
- [ ] T080 [US6] Implement `handle_mark_incomplete(store)` in `src/cli.py` with ID input prompt
- [ ] T081 [US6] Add ID validation call in handle_mark_incomplete using validate_task_id()
- [ ] T082 [US6] Add task existence check using store.get_task() in handle_mark_incomplete
- [ ] T083 [US6] Add "task not found" error display in handle_mark_incomplete if ID doesn't exist
- [ ] T084 [US6] Call store.mark_incomplete() in handle_mark_incomplete
- [ ] T085 [US6] Display "✓ Task marked as incomplete!" success message in handle_mark_incomplete
- [ ] T086 [US6] Add error handling (try-catch) around handle_mark_incomplete for unexpected errors
- [ ] T087 [US6] Register handle_mark_incomplete in CLI menu router for option 6

---

## Phase 9: User Story 7 - Help Command (Priority: P2)

**Story Goal**: Users can view help menu with all commands and descriptions

**Independent Test Criteria**:
- User can select option 7 and see help menu
- Help displays all 9 commands with descriptions
- Commands grouped logically (Task Management, Status Management, System)
- Each command includes command number and brief description
- Help formatting is clear and readable

**Implementation Tasks**:
- [ ] T088 [US7] Implement `handle_help()` in `src/cli.py` with formatted help text
- [ ] T089 [US7] Add header "=== Todo App Help ===" to handle_help
- [ ] T090 [US7] Add Task Management section with commands 1-4 descriptions in handle_help
- [ ] T091 [US7] Add Status Management section with commands 5-6 descriptions in handle_help
- [ ] T092 [US7] Add System section with commands 7-9 descriptions in handle_help
- [ ] T093 [US7] Add note about task IDs and status indicators at bottom of help
- [ ] T094 [US7] Register handle_help in CLI menu router for option 7

---

## Phase 10: User Story 8 - Menu Navigation System (Priority: P2)

**Story Goal**: Interactive menu system for navigating all commands

**Independent Test Criteria**:
- Main menu displays with all 9 options numbered
- Valid option (1-9) executes corresponding command
- Invalid option (0, 10, letters) displays error and redisplays menu
- Exit option (9) displays "Goodbye!" and terminates
- All commands return to menu after completion (except Exit)
- Ctrl+C displays "Goodbye!" and exits gracefully

**Implementation Tasks**:
- [ ] T095 [US8] Implement `display_menu()` in `src/cli.py` showing numbered options 1-9
- [ ] T096 [US8] Add header "=== Todo Console App ===" to display_menu
- [ ] T097 [US8] Implement `handle_menu_choice(choice, store)` router in `src/cli.py`
- [ ] T098 [US8] Add menu input prompt "Enter your choice (1-9):" in main loop
- [ ] T099 [US8] Implement menu choice validation in handle_menu_choice (numeric, 1-9 range)
- [ ] T100 [US8] Add error message for non-numeric input: "Invalid input. Please enter a number."
- [ ] T101 [US8] Add error message for out-of-range input: "Invalid option. Please enter a number between 1 and 9."
- [ ] T102 [US8] Add case-insensitive string to int conversion for menu choice
- [ ] T103 [US8] Implement main() function loop in `src/main.py` calling display_menu()
- [ ] T104 [US8] Add menu input capture in main() loop and pass to handle_menu_choice()
- [ ] T105 [US8] Add KeyboardInterrupt handler (try-catch) in main() for Ctrl+C
- [ ] T106 [US8] Add "\nGoodbye!" display on KeyboardInterrupt in main()
- [ ] T107 [US8] Add sys.exit(0) on Exit option (choice 9)
- [ ] T108 [US8] Add brief pause after each command completion for readability
- [ ] T109 [US8] Import TaskStore in `src/main.py` and initialize instance in main()
- [ ] T110 [US8] Add `if __name__ == "__main__": main()` guard in `src/main.py`

---

## Phase 11: Polish & Cross-Cutting Concerns

**Story Goal**: Final refinement of user experience and edge case handling

**Independent Test Criteria**:
- All error messages are clear and actionable
- Unicode characters (emojis, Chinese, Arabic) display correctly
- Long titles (500 chars) and descriptions (2000 chars) display without breaking
- All 8 user stories pass acceptance scenarios
- Application terminates cleanly (exit code 0)
- All functional requirements met (FR-001 through FR-020)

**Implementation Tasks**:
- [ ] T111 [P] Test create task with 500 character title in `src/utils.py` validation
- [ ] T112 [P] Test create task with 2000 character description in validation
- [ ] T113 [P] Test create task with emojis 🎉✨ in title/description
- [ ] T114 [P] Test create task with Chinese characters 完成 in title
- [ ] T115 [P] Test create task with Arabic characters in title
- [ ] T116 [P] Test view tasks with 50 tasks created for performance
- [ ] T117 [P] Test rapid consecutive operations (create, update, delete)
- [ ] T118 [P] Test Ctrl+C interrupt during various operations
- [ ] T119 Add consistent error message format in all handlers: "✗ [Operation] failed: [reason]"
- [ ] T120 Add spacing and separators between menu displays for readability
- [ ] T121 Ensure all descriptions handle empty string display correctly
- [ ] T122 Validate FR-001: CLI interface with interactive menu (menu system functional)
- [ ] T123 Validate FR-002: Create task with title and description (creation works)
- [ ] T124 Validate FR-003: Title validation (empty/whitespace rejected)
- [ ] T125 Validate FR-004: View all tasks with status (list view works)
- [ ] T126 Validate FR-005: Update task title/description (updates work)
- [ ] T127 Validate FR-006: Delete task by ID (deletion works)
- [ ] T128 Validate FR-007: Mark task complete (status change works)
- [ ] T129 Validate FR-008: Mark task incomplete (status change works)
- [ ] T130 Validate FR-009: Status indicators (✓/○ display correctly)
- [ ] T131 Validate FR-010: Help command (help displays)
- [ ] T132 Validate FR-011: Auto-generated unique IDs (IDs increment correctly)
- [ ] T133 Validate FR-012: Task metadata storage (all fields stored)
- [ ] T134 Validate FR-013: In-memory storage (data structure works)
- [ ] T135 Validate FR-014: Task ID validation (invalid IDs rejected)
- [ ] T136 Validate FR-015: Invalid menu input handling (errors shown)
- [ ] T137 Validate FR-016: Unicode character support (display works)
- [ ] T138 Validate FR-017: Length constraints (500/2000 char limits)
- [ ] T139 Validate FR-018: Empty task list message (shown correctly)
- [ ] T140 Validate FR-019: Graceful exit (Ctrl+C and exit option work)
- [ ] T141 Validate FR-020: Clear error messages (all errors actionable)
- [ ] T142 Test User Story 1: Basic Task Creation (all 4 acceptance scenarios)
- [ ] T143 Test User Story 2: View All Tasks (all 4 acceptance scenarios)
- [ ] T144 Test User Story 3: Update Existing Task (all 5 acceptance scenarios)
- [ ] T145 Test User Story 4: Delete Task (all 4 acceptance scenarios)
- [ ] T146 Test User Story 5: Mark Task as Complete (all 4 acceptance scenarios)
- [ ] T147 Test User Story 6: Mark Task as Incomplete (all 3 acceptance scenarios)
- [ ] T148 Test User Story 7: Help Command (all 3 acceptance scenarios)
- [ ] T149 Test User Story 8: Menu Navigation System (all 5 acceptance scenarios)

---

## Dependencies (Story Completion Order)

```
Phase 1: Setup (T001-T006)
    ↓
Phase 2: Foundational (T007-T024) ← Must complete before any user story
    ↓
┌─────────────┬─────────────┬─────────────┬─────────────┐
│ US1: Create │ US2: View   │ US3: Update │ US4: Delete │
│ (T025-T035) │ (T036-T047) │ (T048-T060) │ (T061-T071) │
└─────────────┴─────────────┴─────────────┴─────────────┘
    ↓               ↓               ↓               ↓
┌─────────────────────────────────────────────────────────┐
│ US5: Mark Complete   US6: Mark Incomplete               │
│ (T072-T079)          (T080-T087)                        │
└─────────────────────────────────────────────────────────┘
    ↓                   ↓
┌─────────────────────────────────────────────────────────┐
│ US7: Help Command    US8: Menu Navigation               │
│ (T088-T094)          (T095-T110)                        │
└─────────────────────────────────────────────────────────┘
    ↓                   ↓
Phase 11: Polish (T111-T149)
```

**Note**: User Stories 1-6 are primarily independent and can be implemented in parallel after Phase 2. However, US2 (View All Tasks) is useful for validating other stories. US8 (Menu Navigation) ties everything together and should be implemented before final polish.

---

## Parallel Execution Examples

### Phase 1: Setup
- T002, T003, T004, T005, T006 can all run in parallel (different files, no dependencies)

### Phase 2: Foundational
- T007-T012 must run sequentially (Task model methods build on each other)
- T013-T024 must run sequentially (TaskStore methods build on Task model)

### User Stories (Phases 3-8)
Within each user story phase, tasks with `[P]` marker can run in parallel:
- **US1**: T025-T026 can run in parallel (validation functions in different files)
- **US2**: T036-T037 can run in parallel (display functions in different files)
- **US3-8**: Most tasks sequential (handlers build on validation/store)

### Phase 11: Polish
- T111-T118 can run in parallel (test tasks for different edge cases)
- T122-T141 can run in parallel (validation tasks for different requirements)
- T142-T149 can run in parallel (test tasks for different user stories)

---

## Implementation Strategy

### MVP (Minimum Viable Product) Scope
For quickest delivery of a working console app:
1. Complete Phase 1 (Setup) - Tasks T001-T006
2. Complete Phase 2 (Foundational) - Tasks T007-T024
3. Complete Phase 3 (US1: Create Task) - Tasks T025-T035
4. Complete Phase 4 (US2: View Tasks) - Tasks T036-T047
5. Complete Phase 10 (US8: Menu Navigation) - Tasks T095-T110

This gives users ability to create and view tasks, demonstrating basic functionality.

### Incremental Delivery
After MVP, add features incrementally:
1. US3: Update Task - Allows task modification
2. US4: Delete Task - Enables task cleanup
3. US5: Mark Complete - Progress tracking
4. US6: Mark Incomplete - Error recovery
5. US7: Help - User documentation
6. Phase 11: Polish - Edge cases and refinement

### Testing Strategy
- Manual testing via `/console-test` skill after each user story
- Test edge cases (Unicode, long text, rapid operations) in Phase 11
- Validate all functional requirements (FR-001 through FR-020)
- Run through all user story acceptance scenarios

---

## Task Summary

**Total Tasks**: 149

**Tasks per Phase**:
- Phase 1 (Setup): 6 tasks
- Phase 2 (Foundational): 18 tasks
- Phase 3 (US1 - Create): 11 tasks
- Phase 4 (US2 - View): 12 tasks
- Phase 5 (US3 - Update): 13 tasks
- Phase 6 (US4 - Delete): 11 tasks
- Phase 7 (US5 - Mark Complete): 8 tasks
- Phase 8 (US6 - Mark Incomplete): 8 tasks
- Phase 9 (US7 - Help): 7 tasks
- Phase 10 (US8 - Menu): 16 tasks
- Phase 11 (Polish): 39 tasks

**Parallel Opportunities**: ~20 tasks can run in parallel across phases (marked with [P])

**Estimated Effort**:
- MVP (Setup + Foundational + US1 + US2 + US8): 63 tasks
- Complete All Phases: 149 tasks

**Validation**:
✅ All tasks follow checklist format (checkbox, ID, [P] marker, [Story] label, file path)
✅ Each user story has independent test criteria
✅ Dependencies clearly documented
✅ Parallel execution identified
✅ MVP scope defined for incremental delivery
