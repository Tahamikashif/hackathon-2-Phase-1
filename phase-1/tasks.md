---

description: "Task list template for feature implementation"
---

# Tasks: Phase I - In-Memory Python Console Todo App

**Input**: Design documents from `/phase-1/specs/phase-1-basic-todo/`
**Prerequisites**: sp.plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python project with pyproject.toml
- [X] T003 [P] Configure linting and formatting tools (ruff, mypy)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Setup in-memory storage framework using Python dict
- [X] T005 [P] Create base models/entities that all stories depend on
- [X] T006 Configure error handling and logging infrastructure
- [X] T007 Setup environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description

**Independent Test**: The system should allow users to add tasks with a title (1-100 characters) and optional description (0-500 characters), creating a task with an auto-generated ID that can be viewed and managed later.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Unit test for Task model validation in tests/unit/test_models/test_task.py
- [ ] T009 [P] [US1] Integration test for add task functionality in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T010 [P] [US1] Create Task model in phase-1/src/models/task.py
- [X] T011 [US1] Implement TodoService.add_task method in phase-1/src/services/todo_service.py
- [X] T012 [US1] Implement CLI command handler for add in phase-1/src/cli/commands.py
- [X] T013 [US1] Add CLI parsing for add command in phase-1/src/cli/parser.py
- [X] T014 [US1] Add validation and error handling for add command
- [X] T015 [US1] Add logging for task creation operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Allow users to view all tasks in a list format showing ID, status, title, and description

**Independent Test**: The system should display all tasks with ID, status (✓/○), title, and description in a readable table format when the list command is executed.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US2] Unit test for list tasks functionality in tests/unit/test_services/test_todo_service.py
- [ ] T017 [P] [US2] Integration test for list command in tests/integration/test_list_tasks.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Enhance TodoService to support list functionality in phase-1/src/services/todo_service.py
- [X] T019 [US2] Implement CLI command handler for list in phase-1/src/cli/commands.py
- [X] T020 [US2] Add CLI parsing for list command in phase-1/src/cli/parser.py
- [X] T021 [US2] Format output as table with status indicators (✓/○)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P3)

**Goal**: Allow users to mark tasks as complete or incomplete to track progress

**Independent Test**: The system should toggle the completion status of a task when the complete/incomplete command is used with a valid task ID.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US3] Unit test for mark complete/incomplete functionality in tests/unit/test_services/test_todo_service.py
- [ ] T023 [P] [US3] Integration test for complete/incomplete commands in tests/integration/test_mark_status.py

### Implementation for User Story 3

- [X] T024 [P] [US3] Implement TodoService.mark_complete method in phase-1/src/services/todo_service.py
- [X] T025 [P] [US3] Implement TodoService.mark_incomplete method in phase-1/src/services/todo_service.py
- [X] T026 [US3] Implement CLI command handlers for complete/incomplete in phase-1/src/cli/commands.py
- [X] T027 [US3] Add CLI parsing for complete/incomplete commands in phase-1/src/cli/parser.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Existing Tasks (Priority: P4)

**Goal**: Allow users to update the title and/or description of existing tasks

**Independent Test**: The system should allow users to update the title and/or description of a task using its ID.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US4] Unit test for update task functionality in tests/unit/test_services/test_todo_service.py
- [ ] T029 [P] [US4] Integration test for update command in tests/integration/test_update_task.py

### Implementation for User Story 4

- [X] T030 [P] [US4] Implement TodoService.update_task method in phase-1/src/services/todo_service.py
- [X] T031 [US4] Implement CLI command handler for update in phase-1/src/cli/commands.py
- [X] T032 [US4] Add CLI parsing for update command with optional title/description in phase-1/src/cli/parser.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P5)

**Goal**: Allow users to delete tasks that they no longer need

**Independent Test**: The system should remove a task after confirmation when the delete command is used with a valid task ID.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US5] Unit test for delete task functionality in tests/unit/test_services/test_todo_service.py
- [ ] T034 [P] [US5] Integration test for delete command with confirmation in tests/integration/test_delete_task.py

### Implementation for User Story 5

- [X] T035 [P] [US5] Implement TodoService.delete_task method in phase-1/src/services/todo_service.py
- [X] T036 [US5] Implement CLI command handler for delete with confirmation in phase-1/src/cli/commands.py
- [X] T037 [US5] Add CLI parsing for delete command in phase-1/src/cli/parser.py
- [X] T038 [US5] Implement confirmation prompt for delete operation

**Checkpoint**: At this point, all user stories should be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T039 [P] Documentation updates in phase-1/docs/
- [X] T040 Code cleanup and refactoring
- [X] T041 Performance optimization across all stories
- [X] T042 [P] Additional unit tests (if requested) in tests/unit/
- [X] T043 Security hardening
- [X] T044 Run quickstart.md validation
- [X] T045 Create README.md with setup instructions
- [X] T046 Create CLAUDE.md with AI context
- [X] T047 Document prompts in docs/prompts.md
- [X] T048 Document iterations in docs/iterations.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model validation in tests/unit/test_models/test_task.py"
Task: "Integration test for add task functionality in tests/integration/test_add_task.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Create Task model in phase-1/src/models/task.py"
Task: "Implement TodoService.add_task method in phase-1/src/services/todo_service.py"
Task: "Implement CLI command handler for add in phase-1/src/cli/commands.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence