# Tasks: Todo App Phase II Enhancements

**Input**: Design documents from `/specs/002-todo-enhancements/`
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

## Phase 3: User Story 1 - Set Task Priority (Priority: P1) 🎯 MVP

**Goal**: Allow users to assign priorities to their tasks so that they can focus on the most important items first

**Independent Test**: Can be fully tested by creating tasks with different priorities and verifying they can be sorted or filtered by priority.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T014 [P] [US1] Contract test for add task with priority endpoint in tests/contract/test_add_task_priority.py
- [X] T015 [P] [US1] Integration test for set task priority user journey in tests/integration/test_set_priority.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Enhance Task model in src/entities/task.py with priority field and validation
- [X] T017 [P] [US1] Update TaskManager in src/use_cases/task_manager.py to handle priority operations
- [X] T018 [US1] Implement CLI command handler for priority in src/adapters/cli_adapter.py (depends on T016, T017)
- [X] T019 [US1] Implement set priority functionality in src/use_cases/task_manager.py
- [X] T020 [US1] Add priority validation and error handling following clean architecture
- [X] T021 [US1] Update in-memory repository to support priority operations in src/adapters/in_memory_repo.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Tag Tasks (Priority: P1)

**Goal**: Allow users to tag their tasks with categories so that they can group related tasks together

**Independent Test**: Can be fully tested by adding tags to tasks and then filtering or searching by those tags.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T022 [P] [US2] Contract test for add tags to task endpoint in tests/contract/test_add_tags.py
- [X] T023 [P] [US2] Integration test for tag tasks user journey in tests/integration/test_tag_tasks.py

### Implementation for User Story 2

- [X] T024 [P] [US2] Enhance Task model in src/entities/task.py with tags field and validation
- [X] T025 [US2] Update TaskManager in src/use_cases/task_manager.py to handle tag operations
- [X] T026 [US2] Implement CLI command handler for tagging in src/adapters/cli_adapter.py
- [X] T027 [US2] Implement tag functionality in src/use_cases/task_manager.py
- [X] T028 [US2] Update in-memory repository to support tag operations in src/adapters/in_memory_repo.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search Tasks (Priority: P1)

**Goal**: Allow users to search their tasks by title, description, or tags so that they can quickly find specific tasks

**Independent Test**: Can be fully tested by creating tasks with specific content and then searching for that content.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T029 [P] [US3] Contract test for search tasks endpoint in tests/contract/test_search_tasks.py
- [X] T030 [P] [US3] Integration test for search tasks user journey in tests/integration/test_search_tasks.py

### Implementation for User Story 3

- [X] T031 [P] [US3] Create SearchError in src/use_cases/exceptions.py
- [X] T032 [US3] Implement search functionality in src/use_cases/task_manager.py
- [X] T033 [US3] Implement CLI command handler for search in src/adapters/cli_adapter.py
- [X] T034 [US3] Update in-memory repository to support search operations in src/adapters/in_memory_repo.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Filter Tasks (Priority: P2)

**Goal**: Allow users to filter their tasks by status (completed/incomplete), priority, or tags so that they can focus on specific subsets of tasks

**Independent Test**: Can be fully tested by applying different filters and verifying the correct tasks are displayed.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T035 [P] [US4] Contract test for filter tasks endpoint in tests/contract/test_filter_tasks.py
- [X] T036 [P] [US4] Integration test for filter tasks user journey in tests/integration/test_filter_tasks.py

### Implementation for User Story 4

- [X] T037 [P] [US4] Update TaskManager in src/use_cases/task_manager.py to handle filter operations
- [X] T038 [US4] Implement filter functionality in src/use_cases/task_manager.py
- [X] T039 [US4] Implement CLI command handler for filter in src/adapters/cli_adapter.py
- [X] T040 [US4] Update in-memory repository to support filter operations in src/adapters/in_memory_repo.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Sort Tasks (Priority: P2)

**Goal**: Allow users to sort their tasks by various criteria (priority, due date, creation date, title) so that they can organize them in a meaningful way

**Independent Test**: Can be fully tested by sorting tasks by different criteria and verifying the order is correct.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T041 [P] [US5] Contract test for sort tasks endpoint in tests/contract/test_sort_tasks.py
- [X] T042 [P] [US5] Integration test for sort tasks user journey in tests/integration/test_sort_tasks.py

### Implementation for User Story 5

- [X] T043 [P] [US5] Update TaskManager in src/use_cases/task_manager.py to handle sort operations
- [X] T044 [US5] Implement sort functionality in src/use_cases/task_manager.py
- [X] T045 [US5] Implement CLI command handler for sort in src/adapters/cli_adapter.py
- [X] T046 [US5] Update in-memory repository to support sort operations in src/adapters/in_memory_repo.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T047 [P] Documentation updates in docs/ ensuring Python 3.13+ compatibility
- [X] T048 Code cleanup and refactoring maintaining clean architecture principles
- [X] T049 Performance optimization for in-memory operations
- [X] T050 [P] Additional unit tests (if requested) in tests/unit/
- [X] T051 Security hardening for CLI interface
- [X] T052 Run quickstart.md validation ensuring no feature creep beyond Basic Level
- [X] T053 Verify all code is readable, testable, and modular as per constitution
- [X] T054 Update main.py to support new features
- [X] T055 Update settings.py in config/ for new feature constants
- [X] T056 Implement proper error handling and user-friendly messages for new features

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
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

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
Task: "Contract test for add task with priority endpoint in tests/contract/test_add_task_priority.py"
Task: "Integration test for set task priority user journey in tests/integration/test_set_priority.py"

# Launch all models for User Story 1 together:
Task: "Enhance Task model in src/entities/task.py with priority field and validation"
Task: "Update TaskManager in src/use_cases/task_manager.py to handle priority operations"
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