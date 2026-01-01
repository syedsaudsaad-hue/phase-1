# Tasks: Todo App Phase III Advanced Features

**Input**: Design documents from `/specs/003-advanced-features/`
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

## Phase 3: User Story 1 - Set Due Dates (Priority: P1) 🎯 MVP

**Goal**: Allow users to assign due dates to their tasks so that they can track deadlines and manage their time effectively

**Independent Test**: Can be fully tested by creating tasks with due dates and verifying they can be sorted or filtered by due date.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T014 [P] [US1] Contract test for add task with due date endpoint in tests/contract/test_add_task_due_date.py
- [ ] T015 [P] [US1] Integration test for set due date user journey in tests/integration/test_set_due_date.py

### Implementation for User Story 1

- [ ] T016 [P] [US1] Enhance Task model in src/entities/task.py with due date field and validation
- [ ] T017 [P] [US1] Update TaskManager in src/use_cases/task_manager.py to handle due date operations
- [ ] T018 [US1] Implement CLI command handler for due date in src/adapters/cli_adapter.py (depends on T016, T017)
- [ ] T019 [US1] Implement set due date functionality in src/use_cases/task_manager.py
- [ ] T020 [US1] Add due date validation and error handling following clean architecture
- [ ] T021 [US1] Update in-memory repository to support due date operations in src/adapters/in_memory_repo.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Create Recurring Tasks (Priority: P1)

**Goal**: Allow users to create recurring tasks so that they don't have to manually create repetitive tasks

**Independent Test**: Can be fully tested by creating a recurring task and verifying that it generates future instances according to the specified recurrence rule.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US2] Contract test for add recurring task endpoint in tests/contract/test_add_recurring_task.py
- [ ] T023 [P] [US2] Integration test for create recurring task user journey in tests/integration/test_create_recurring_task.py

### Implementation for User Story 2

- [ ] T024 [P] [US2] Enhance Task model in src/entities/task.py with recurrence rule field and validation
- [ ] T025 [US2] Update TaskManager in src/use_cases/task_manager.py to handle recurrence operations
- [ ] T026 [US2] Implement CLI command handler for recurrence in src/adapters/cli_adapter.py
- [ ] T027 [US2] Implement recurrence algorithm in src/use_cases/task_manager.py
- [ ] T028 [US2] Update in-memory repository to support recurrence operations in src/adapters/in_memory_repo.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Set Reminders (Priority: P2)

**Goal**: Allow users to set reminders for their tasks so that they don't miss important deadlines

**Independent Test**: Can be fully tested by setting reminders and verifying they appear when expected.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T029 [P] [US3] Contract test for set reminder endpoint in tests/contract/test_set_reminder.py
- [ ] T030 [P] [US3] Integration test for reminder user journey in tests/integration/test_reminder.py

### Implementation for User Story 3

- [ ] T031 [P] [US3] Enhance Task model in src/entities/task.py with reminders field and validation
- [ ] T032 [US3] Update TaskManager in src/use_cases/task_manager.py to handle reminder operations
- [ ] T033 [US3] Implement CLI command handler for reminders in src/adapters/cli_adapter.py
- [ ] T034 [US3] Implement reminder functionality in src/use_cases/task_manager.py
- [ ] T035 [US3] Update in-memory repository to support reminder operations in src/adapters/in_memory_repo.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - CLI Interactions for Advanced Features (Priority: P2)

**Goal**: Allow users to manage advanced features through the CLI so that they can efficiently configure due dates, recurring tasks, and reminders

**Independent Test**: Can be fully tested by using CLI commands to set due dates, recurrence rules, and reminders.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T036 [P] [US4] Contract test for CLI interactions endpoint in tests/contract/test_cli_interactions.py
- [ ] T037 [P] [US4] Integration test for CLI interactions user journey in tests/integration/test_cli_interactions.py

### Implementation for User Story 4

- [ ] T038 [P] [US4] Update CLI adapter in src/adapters/cli_adapter.py to support all new commands
- [ ] T039 [US4] Implement check-reminders command in src/adapters/cli_adapter.py
- [ ] T040 [US4] Implement generate-recurrences command in src/adapters/cli_adapter.py
- [ ] T041 [US4] Update main.py to support new CLI commands
- [ ] T042 [US4] Update settings.py in config/ for new CLI options

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T043 [P] Documentation updates in docs/ ensuring Python 3.13+ compatibility
- [ ] T044 Code cleanup and refactoring maintaining clean architecture principles
- [ ] T045 Performance optimization for in-memory operations
- [ ] T046 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T047 Security hardening for CLI interface
- [ ] T048 Run quickstart.md validation ensuring no feature creep beyond Basic Level
- [ ] T049 Verify all code is readable, testable, and modular as per constitution
- [ ] T050 Handle edge cases for missed dates and multiple recurrences
- [ ] T051 Implement proper error handling and user-friendly messages for new features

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
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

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
Task: "Contract test for add task with due date endpoint in tests/contract/test_add_task_due_date.py"
Task: "Integration test for set due date user journey in tests/integration/test_set_due_date.py"

# Launch all models for User Story 1 together:
Task: "Enhance Task model in src/entities/task.py with due date field and validation"
Task: "Update TaskManager in src/use_cases/task_manager.py to handle due date operations"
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
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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