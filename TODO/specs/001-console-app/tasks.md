# Tasks: Phase 0 Console Todo App

**Input**: Design documents from `/specs/001-console-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-interface.md

**Tests**: Tests are NOT explicitly requested in the specification, so they are optional. This task list includes test tasks for quality assurance but can be skipped for faster MVP delivery.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths assume single project structure as specified in plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure (src/, tests/, specs/)
- [x] T002 Create README.md with project overview and quickstart instructions
- [x] T003 [P] Create requirements-dev.txt with pytest, ruff, mypy dependencies
- [x] T004 [P] Create .gitignore with Python patterns (__pycache__, *.pyc, venv/, .pytest_cache/)
- [x] T005 [P] Configure ruff in pyproject.toml with strict mode settings
- [x] T006 [P] Configure mypy in pyproject.toml with strict type checking

**Checkpoint**: Project structure ready - foundational code can now be created

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T007 Create Task dataclass in src/todo.py with id, description, completed attributes
- [x] T008 Implement Task.__post_init__ validation (trim whitespace, check empty, check length <=500)
- [x] T009 Implement Task.mark_complete() method in src/todo.py
- [x] T010 Implement Task.display_description() method with 100-char truncation in src/todo.py
- [x] T011 Implement Task.__str__() method for list display format in src/todo.py
- [x] T012 Create TaskManager class in src/todo.py with tasks list and next_id counter
- [x] T013 Implement TaskManager.add_task(description) method in src/todo.py
- [x] T014 Implement TaskManager.get_all_tasks() method in src/todo.py
- [x] T015 Implement TaskManager.get_task_by_id(id) method in src/todo.py
- [x] T016 Implement TaskManager.complete_task(id) method in src/todo.py
- [x] T017 Implement TaskManager.delete_task(id) method in src/todo.py
- [x] T018 Create signal_handler function for graceful Ctrl+C exit in src/todo.py
- [x] T019 Register signal handler with signal.signal(signal.SIGINT, ...) in src/todo.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and List Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to create tasks and view their task list

**Independent Test**: Start app, add tasks with "add <description>", list tasks with "list", verify output format

### Tests for User Story 1 (OPTIONAL - recommended for quality)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T020 [P] [US1] Create tests/test_task.py with Task creation tests (valid, empty, too long)
- [ ] T021 [P] [US1] Add Task validation tests in tests/test_task.py (whitespace trim, length limits)
- [ ] T022 [P] [US1] Create tests/test_commands.py with add_task command tests
- [ ] T023 [P] [US1] Add list_tasks command tests in tests/test_commands.py (empty list, populated list)
- [ ] T024 [P] [US1] Create tests/test_integration.py with US1 acceptance scenario tests

### Implementation for User Story 1

- [x] T025 [P] [US1] Implement parse_command(input_line) function in src/todo.py (split command and args)
- [x] T026 [P] [US1] Implement validate_description(desc) function in src/todo.py
- [x] T027 [US1] Implement handle_add(task_manager, args) command handler in src/todo.py
- [x] T028 [US1] Implement handle_list(task_manager) command handler in src/todo.py
- [x] T029 [US1] Create main_loop(task_manager) REPL function in src/todo.py
- [x] T030 [US1] Implement welcome message display in main_loop() in src/todo.py
- [x] T031 [US1] Implement command prompt display ("> ") in main_loop() in src/todo.py
- [x] T032 [US1] Implement command dispatch logic (if/elif for add, list) in main_loop() in src/todo.py
- [x] T033 [US1] Add empty line handling (ignore and redisplay prompt) in main_loop() in src/todo.py
- [x] T034 [US1] Create main() entry point function in src/todo.py
- [x] T035 [US1] Add if __name__ == "__main__": main() block in src/todo.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (add + list commands work)

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Allow users to mark tasks as completed and see completion status

**Independent Test**: Start app, add tasks, mark some complete with "complete <id>", list tasks and verify [✓] indicator

### Tests for User Story 2 (OPTIONAL - recommended for quality)

- [ ] T036 [P] [US2] Add complete_task tests in tests/test_commands.py (valid ID, invalid ID, not found)
- [ ] T037 [P] [US2] Add US2 acceptance scenario tests in tests/test_integration.py

### Implementation for User Story 2

- [ ] T038 [P] [US2] Implement validate_task_id(id_str, task_manager) function in src/todo.py
- [ ] T039 [US2] Implement handle_complete(task_manager, args) command handler in src/todo.py
- [ ] T040 [US2] Add "complete" command to dispatch logic in main_loop() in src/todo.py
- [ ] T041 [US2] Update handle_list() to display completion status ([✓] vs [ ]) in src/todo.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently (add + list + complete)

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Allow users to remove tasks from their list

**Independent Test**: Start app, add tasks, delete some with "delete <id>", list tasks and verify deletion + ID preservation

### Tests for User Story 3 (OPTIONAL - recommended for quality)

- [ ] T042 [P] [US3] Add delete_task tests in tests/test_commands.py (valid ID, invalid ID, not found)
- [ ] T043 [P] [US3] Add US3 acceptance scenario tests in tests/test_integration.py

### Implementation for User Story 3

- [ ] T044 [US3] Implement handle_delete(task_manager, args) command handler in src/todo.py
- [ ] T045 [US3] Add "delete" command to dispatch logic in main_loop() in src/todo.py

**Checkpoint**: All core user stories (US1, US2, US3) should now be independently functional

---

## Phase 6: User Story 4 - Exit Application (Priority: P1)

**Goal**: Allow users to cleanly exit the application

**Independent Test**: Start app, type "exit" or "quit", verify "Goodbye!" message and clean termination

### Tests for User Story 4 (OPTIONAL)

- [ ] T046 [P] [US4] Add exit/quit command tests in tests/test_commands.py
- [ ] T047 [P] [US4] Add Ctrl+C handling test in tests/test_integration.py

### Implementation for User Story 4

- [ ] T048 [P] [US4] Implement handle_exit() command handler in src/todo.py (display "Goodbye!" and sys.exit(0))
- [ ] T049 [US4] Add "exit" and "quit" commands to dispatch logic in main_loop() in src/todo.py

**Checkpoint**: All priority user stories complete - application is fully functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T050 [P] Implement handle_help() command handler with formatted command list in src/todo.py
- [ ] T051 Add "help" command to dispatch logic in main_loop() in src/todo.py
- [ ] T052 Implement handle_unknown(command) for unknown commands with error message in src/todo.py
- [ ] T053 Add unknown command handling to dispatch logic (else clause) in main_loop() in src/todo.py
- [ ] T054 Add try-except around main_loop to catch and display ValueError as user-friendly errors in src/todo.py
- [ ] T055 [P] Add type hints to all functions and classes in src/todo.py
- [ ] T056 [P] Run ruff check and fix any linting issues in src/
- [ ] T057 [P] Run mypy and fix any type checking errors in src/
- [ ] T058 [P] Add docstrings to Task class and TaskManager class in src/todo.py
- [ ] T059 Run pytest (if tests written) and verify all tests pass
- [ ] T060 Manual test: Run through all acceptance scenarios from spec.md
- [ ] T061 Manual test: Test all edge cases from spec.md (empty input, long descriptions, special characters)
- [ ] T062 [P] Update README.md with usage examples and command reference
- [ ] T063 Verify application meets all success criteria (SC-001 through SC-008) from spec.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User Story 1 (Phase 3): Can start after Foundational - No dependencies on other stories
  - User Story 2 (Phase 4): Can start after Foundational - Builds on US1 but independently testable
  - User Story 3 (Phase 5): Can start after Foundational - Independently testable
  - User Story 4 (Phase 6): Can start after Foundational - No dependencies on other stories
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Core MVP - MUST complete first
- **User Story 2 (P2)**: Extends US1 (requires list command) - Recommended second
- **User Story 3 (P3)**: Independent of US2 - Can implement before or after US2
- **User Story 4 (P1)**: Critical UX - Recommended to implement early or alongside US1

**Recommended Order**: US1 → US4 → US2 → US3 (get core + exit working, then add completion, then deletion)

### Within Each User Story

**If including tests**:
1. Tests MUST be written and FAIL before implementation
2. Tests → Implementation → Verify tests pass

**General pattern**:
1. Command handler function
2. Integration into main_loop dispatch
3. Validation and error handling
4. Testing (manual or automated)

### Parallel Opportunities

**Setup phase** (Phase 1):
- All tasks marked [P] can run in parallel: T003, T004, T005, T006

**Foundational phase** (Phase 2):
- Tasks T007-T011 (Task class) can be developed together
- Tasks T012-T017 (TaskManager class) can be developed together
- Tasks T018-T019 (Signal handler) can be developed in parallel

**User Story 1 tests** (if included):
- All test tasks T020-T024 can be written in parallel

**User Story 1 implementation**:
- T025-T026 (utility functions) can be developed in parallel
- T027-T028 (command handlers) can be developed in parallel after T025-T026

**User Story 2, 3, 4 tests** (if included):
- Each story's test tasks can be written in parallel

**Polish phase**:
- T050-T058 (code quality tasks) can run in parallel
- T056, T057, T058 (linting, type checking, docs) are independent

---

## Parallel Example: User Story 1 Implementation

```bash
# Scenario: Implementing US1 with 2 developers

Developer A:
- T025: Implement parse_command() function
- T027: Implement handle_add() handler
- T029-T035: Implement main_loop and entry point

Developer B:
- T026: Implement validate_description() function
- T028: Implement handle_list() handler

Both developers work independently on different functions, then integrate.
```

---

## Implementation Strategy

### MVP First (User Story 1 + 4 Only)

1. Complete Phase 1: Setup (T001-T006)
2. Complete Phase 2: Foundational (T007-T019)
3. Complete Phase 3: User Story 1 (T020-T035 or skip tests for faster MVP)
4. Complete Phase 6: User Story 4 (T046-T049 or skip tests)
5. Add help + unknown command handling (T050-T053)
6. **STOP and VALIDATE**: Test US1+US4 independently
7. Run application, verify add/list/exit/quit work correctly
8. Deploy/demo if ready

**Result**: Working console app where users can add tasks, view list, and exit cleanly.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 + 4 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add Polish (help, error handling) → Final release
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (or divide by modules: Task class vs TaskManager)
2. Once Foundational is done:
   - Developer A: User Story 1 (add + list)
   - Developer B: User Story 4 (exit) + User Story 2 (complete)
   - Developer C: User Story 3 (delete) + Polish (help, errors)
3. Stories complete and integrate independently
4. Final integration testing and manual validation

---

## Notes

- **[P] tasks**: Different files or independent functions, no dependencies
- **[Story] label**: Maps task to specific user story for traceability
- **Tests are optional**: Can skip T020-T024, T036-T037, T042-T043, T046-T047 for faster delivery
- **File paths**: All code in single file `src/todo.py` per plan.md
- Each user story should be independently completable and testable
- Stop at any checkpoint to validate story independently
- Commit after each task or logical group
- **Single file design**: All implementation in `src/todo.py` (~300-500 lines total)
- **No external dependencies**: Only Python 3.11+ stdlib required for running app
- **Development dependencies**: pytest, ruff, mypy only needed for testing/quality checks

---

## Task Count Summary

- **Total Tasks**: 63
- **Setup (Phase 1)**: 6 tasks
- **Foundational (Phase 2)**: 13 tasks (CRITICAL - blocks all stories)
- **User Story 1**: 16 tasks (11 implementation + 5 optional tests)
- **User Story 2**: 6 tasks (4 implementation + 2 optional tests)
- **User Story 3**: 4 tasks (2 implementation + 2 optional tests)
- **User Story 4**: 4 tasks (2 implementation + 2 optional tests)
- **Polish**: 14 tasks

**Parallel Opportunities**: 24 tasks marked [P] can run in parallel within their phase

**MVP Minimum**: T001-T035 + T046-T049 + T050-T053 = ~45 tasks (excluding optional tests, minimum working app)

**Recommended MVP**: T001-T019 (Setup + Foundation) + T025-T035 (US1 implementation) + T048-T049 (US4 exit) + T050-T053 (help/errors) = ~35 tasks for core working experience
