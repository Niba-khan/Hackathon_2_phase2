# Tasks: Todo Web Application

**Input**: Design documents from `/specs/001-todo-web-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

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

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure with backend and frontend directories per implementation plan
- [x] T002 [P] Initialize Next.js 16+ project with App Router in frontend/ directory
- [x] T003 [P] Initialize Python FastAPI project with SQLModel dependencies in backend/
- [x] T004 [P] Configure linting and formatting tools for both frontend (ESLint, Prettier) and backend (Black, Flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T005 Setup database schema and migrations framework using SQLModel in backend/src/models/
- [x] T006 [P] Implement authentication/authorization framework using Better Auth with JWT tokens in backend/src/auth/
- [x] T007 [P] Setup API routing and middleware structure in backend/src/api/
- [x] T008 Create base models/entities that all stories depend on in backend/src/models/
- [x] T009 Configure error handling and logging infrastructure in backend/src/utils/
- [x] T010 Setup environment configuration management for secrets (BETTER_AUTH_SECRET) in backend/.env and frontend/.env.local
- [x] T011 [P] Set up database connection pool for Neon Serverless PostgreSQL in backend/src/database/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and Manage Personal Todo Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to create, view, update, and delete their personal todo tasks through a web interface

**Independent Test**: The system allows a user to create a new task, view their list of tasks, update task details, and delete tasks, with all operations restricted to their own tasks only.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T012 [P] [US1] Contract test for POST /todos endpoint in backend/tests/api/test_todos.py
- [ ] T013 [P] [US1] Contract test for GET /todos endpoint in backend/tests/api/test_todos.py
- [ ] T014 [P] [US1] Contract test for PUT /todos/{task_id} endpoint in backend/tests/api/test_todos.py
- [ ] T015 [P] [US1] Contract test for DELETE /todos/{task_id} endpoint in backend/tests/api/test_todos.py
- [ ] T016 [P] [US1] Integration test for user task isolation in backend/tests/integration/test_task_isolation.py

### Implementation for User Story 1

- [x] T017 [P] [US1] Create TodoTask model in backend/src/models/todo_task.py
- [x] T018 [P] [US1] Create TodoService in backend/src/services/todo_service.py
- [x] T019 [US1] Implement POST /todos endpoint in backend/src/api/todos.py (depends on T017, T018)
- [x] T020 [US1] Implement GET /todos endpoint in backend/src/api/todos.py
- [x] T021 [US1] Implement PUT /todos/{task_id} endpoint in backend/src/api/todos.py
- [x] T022 [US1] Implement DELETE /todos/{task_id} endpoint in backend/src/api/todos.py
- [x] T023 [US1] Add user-scoped validation to ensure users can only access their own tasks in backend/src/api/todos.py
- [x] T024 [US1] Add validation and error handling for todo operations in backend/src/api/todos.py
- [x] T025 [US1] Add logging for todo operations in backend/src/api/todos.py
- [x] T026 [US1] Create Todo form component in frontend/src/components/TodoForm.tsx
- [x] T027 [US1] Create Todo list component in frontend/src/components/TodoList.tsx
- [x] T028 [US1] Create Todo API client service in frontend/src/services/todoApi.ts
- [x] T029 [US1] Implement Todo management page in frontend/src/app/todos/page.tsx
- [x] T030 [US1] Connect frontend components to backend API endpoints with JWT authentication

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Secure Authentication and Authorization (Priority: P1)

**Goal**: Authenticate users via Better Auth, issue JWT tokens, and ensure all API requests are validated against the user's identity before allowing access to task data

**Independent Test**: The system authenticates users via Better Auth, issues JWT tokens, and ensures that all API requests are validated against the user's identity before allowing access to task data.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T031 [P] [US2] Contract test for POST /auth/register endpoint in backend/tests/api/test_auth.py
- [ ] T032 [P] [US2] Contract test for POST /auth/login endpoint in backend/tests/api/test_auth.py
- [ ] T033 [P] [US2] Contract test for POST /auth/logout endpoint in backend/tests/api/test_auth.py
- [ ] T034 [P] [US2] Integration test for JWT token validation in backend/tests/integration/test_jwt_validation.py

### Implementation for User Story 2

- [x] T035 [P] [US2] Create User model in backend/src/models/user.py
- [x] T036 [P] [US2] Create JWTToken model in backend/src/models/jwt_token.py
- [x] T037 [P] [US2] Create AuthenticationSession model in backend/src/models/auth_session.py
- [x] T038 [US2] Implement authentication service in backend/src/services/auth_service.py (depends on T035)
- [x] T039 [US2] Implement JWT utility functions in backend/src/utils/jwt_utils.py
- [x] T040 [US2] Implement POST /auth/register endpoint in backend/src/api/auth.py
- [x] T041 [US2] Implement POST /auth/login endpoint in backend/src/api/auth.py
- [x] T042 [US2] Implement POST /auth/logout endpoint in backend/src/api/auth.py
- [x] T043 [US2] Implement JWT verification middleware in backend/src/middleware/auth_middleware.py
- [x] T044 [US2] Add authentication validation to all protected endpoints in backend/src/api/
- [x] T045 [US2] Create authentication context in frontend/src/context/AuthContext.tsx
- [x] T046 [US2] Create login page component in frontend/src/app/login/page.tsx
- [x] T047 [US2] Create signup page component in frontend/src/app/signup/page.tsx
- [x] T048 [US2] Create logout functionality in frontend/src/components/LogoutButton.tsx
- [x] T049 [US2] Implement JWT token handling in frontend API clients
- [x] T050 [US2] Add route protection to prevent unauthorized access in frontend/src/components/ProtectedRoute.tsx

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Persistent Task Storage (Priority: P2)

**Goal**: Store user tasks persistently in Neon Serverless PostgreSQL and retrieve them accurately when the user accesses the application

**Independent Test**: The system stores user tasks in Neon Serverless PostgreSQL and retrieves them accurately when the user accesses the application.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T051 [P] [US3] Unit test for TodoTask model in backend/tests/models/test_todo_task.py
- [ ] T052 [P] [US3] Unit test for User model in backend/tests/models/test_user.py
- [ ] T053 [P] [US3] Integration test for database persistence in backend/tests/integration/test_database_persistence.py

### Implementation for User Story 3

- [x] T054 [P] [US3] Finalize User model with all required fields in backend/src/models/user.py
- [x] T055 [P] [US3] Finalize TodoTask model with all required fields and relationships in backend/src/models/todo_task.py
- [x] T056 [US3] Implement database migration scripts for all models in backend/migrations/
- [x] T057 [US3] Add database transaction handling to all CRUD operations in backend/src/services/
- [x] T058 [US3] Implement database connection retry logic in backend/src/database/connection.py
- [x] T059 [US3] Add database indexing for performance optimization in backend/src/models/
- [x] T060 [US3] Implement data validation at the model level in backend/src/models/
- [x] T061 [US3] Add database backup and recovery procedures in backend/scripts/db_backup.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T062 [P] Documentation updates in docs/
- [x] T063 Code cleanup and refactoring
- [x] T064 Performance optimization across all stories
- [x] T065 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/
- [x] T066 Security hardening
- [x] T067 Run quickstart.md validation
- [x] T068 Add monitoring and health check endpoints in backend/src/api/health.py
- [x] T069 Implement caching for frequently accessed data in backend/src/cache/
- [x] T070 Add comprehensive error logging and monitoring in backend/src/utils/logging.py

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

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
Task: "Contract test for POST /todos endpoint in backend/tests/api/test_todos.py"
Task: "Contract test for GET /todos endpoint in backend/tests/api/test_todos.py"
Task: "Contract test for PUT /todos/{task_id} endpoint in backend/tests/api/test_todos.py"
Task: "Contract test for DELETE /todos/{task_id} endpoint in backend/tests/api/test_todos.py"

# Launch all models for User Story 1 together:
Task: "Create TodoTask model in backend/src/models/todo_task.py"
Task: "Create TodoService in backend/src/services/todo_service.py"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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