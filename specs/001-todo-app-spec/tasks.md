# Tasks: Todo In-Memory Console Application

**Input**: Design documents from `/specs/001-todo-app-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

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

- [X] T001 Create project structure per implementation plan ensuring clean architecture
- [X] T002 Initialize Python 3.13+ project with dependencies (no external storage dependencies)
- [X] T003 [P] Configure linting and formatting tools for readable, testable code
- [X] T004 [P] Set up spec-driven development workflow with specification templates
- [X] T005 Create src directory structure: entities/, use_cases/, adapters/, config/
- [X] T006 Create tests directory structure: unit/, integration/, fixtures/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T007 Create base Task entity with id, title, description, completed status
- [X] T008 [P] Implement in-memory storage mechanism (no external persistence)
- [X] T009 [P] Setup CLI interface framework for user interaction
- [X] T010 Create base models/entities that all stories depend on
- [X] T011 Configure error handling and logging infrastructure
- [X] T012 Setup environment configuration management
- [X] T013 Implement clean architecture layers (entities, use cases, interface adapters, frameworks)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks to their todo list with a title and optional description

**Independent Test**: Can be fully tested by running the CLI command to add a task and verifying it appears in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T014 [P] [US1] Contract test for add task endpoint in tests/contract/test_add_task.py
- [ ] T015 [P] [US1] Integration test for add task user journey in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Create Task model in src/entities/task.py with id, title, description, completed status
- [X] T017 [P] [US1] Create TaskManager in src/use_cases/task_manager.py for in-memory operations
- [X] T018 [US1] Implement CLI command handler for add task in src/adapters/cli_adapter.py (depends on T016, T017)
- [X] T019 [US1] Implement add task functionality in src/use_cases/task_manager.py
- [X] T020 [US1] Add validation and error handling following clean architecture
- [ ] T021 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to view all their tasks with their ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding tasks and then viewing the complete list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US2] Contract test for list tasks endpoint in tests/contract/test_list_tasks.py
- [ ] T023 [P] [US2] Integration test for list tasks user journey in tests/integration/test_list_tasks.py

### Implementation for User Story 2

- [X] T024 [P] [US2] Create Task model in src/entities/task.py if not already created
- [X] T025 [US2] Implement list tasks functionality in src/use_cases/task_manager.py
- [X] T026 [US2] Implement CLI command handler for list tasks in src/adapters/cli_adapter.py
- [X] T027 [US2] Add validation and error handling for empty list scenario

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Allow users to mark tasks as complete or incomplete to track their progress

**Independent Test**: Can be fully tested by adding a task, marking it complete, then marking it incomplete again.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US3] Contract test for mark complete endpoint in tests/contract/test_mark_complete.py
- [ ] T029 [P] [US3] Integration test for mark complete user journey in tests/integration/test_mark_complete.py

### Implementation for User Story 3

- [X] T030 [P] [US3] Create TaskNotFoundError in src/use_cases/exceptions.py
- [X] T031 [US3] Implement mark complete functionality in src/use_cases/task_manager.py
- [X] T032 [US3] Implement mark incomplete functionality in src/use_cases/task_manager.py
- [X] T033 [US3] Implement CLI command handlers for complete/incomplete in src/adapters/cli_adapter.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Allow users to update existing tasks (title and description)

**Independent Test**: Can be fully tested by adding a task, updating its details, and verifying the changes.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T034 [P] [US4] Contract test for update task endpoint in tests/contract/test_update_task.py
- [ ] T035 [P] [US4] Integration test for update task user journey in tests/integration/test_update_task.py

### Implementation for User Story 4

- [X] T036 [P] [US4] Create ValidationError in src/use_cases/exceptions.py
- [X] T037 [US4] Implement update task functionality in src/use_cases/task_manager.py
- [X] T038 [US4] Implement CLI command handler for update in src/adapters/cli_adapter.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Allow users to delete tasks by ID to remove items that are no longer relevant

**Independent Test**: Can be fully tested by adding tasks, deleting one, and verifying it's no longer in the list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T039 [P] [US5] Contract test for delete task endpoint in tests/contract/test_delete_task.py
- [ ] T040 [P] [US5] Integration test for delete task user journey in tests/integration/test_delete_task.py

### Implementation for User Story 5

- [X] T041 [P] [US5] Create InvalidTaskError in src/use_cases/exceptions.py
- [X] T042 [US5] Implement delete task functionality in src/use_cases/task_manager.py
- [X] T043 [US5] Implement CLI command handler for delete in src/adapters/cli_adapter.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T044 [P] Documentation updates in docs/ ensuring Python 3.13+ compatibility
- [X] T045 Code cleanup and refactoring maintaining clean architecture principles
- [X] T046 Performance optimization for in-memory operations
- [ ] T047 [P] Additional unit tests (if requested) in tests/unit/
- [X] T048 Security hardening for CLI interface
- [X] T049 Run quickstart.md validation ensuring no feature creep beyond Basic Level
- [X] T050 Verify all code is readable, testable, and modular as per constitution
- [X] T051 Create main.py as application entry point
- [X] T052 Create settings.py in config/ for application constants
- [X] T053 Implement proper error handling and user-friendly messages

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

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
Task: "Contract test for add task endpoint in tests/contract/test_add_task.py"
Task: "Integration test for add task user journey in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/entities/task.py with id, title, description, completed status"
Task: "Create TaskManager in src/use_cases/task_manager.py for in-memory operations"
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