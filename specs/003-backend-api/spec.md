# Feature Specification: ObsidianList Backend API with Neon DB

**Feature Branch**: `003-backend-api`
**Created**: 2026-01-09
**Status**: Draft
**Input**: User description: "backend-api-neon - Create extremely detailed specification for the backend (FastAPI) of ObsidianList, with Neon DB exclusive usage"

**Adhering to Constitution Principles**:
- Spec-Driven Development Only (Principle I)
- Reusable Intelligence (Principle III) - Using sqlmodel-schema-skill, neon-db-connection-skill, better-auth-skill, jwt-security-skill, user-isolation-skill, fastapi-endpoint-skill, openai-agents-assistant-skill
- Zero Trust Security Model (Principle VII) - JWT verification on every request, user-scoped data access only
- Database-First Data Integrity (Principle VIII) - SQLModel models with referential integrity
- CRITICAL: Neon DB backend-only access (frontend NEVER connects directly)

## Overview

The ObsidianList backend API is a secure, high-performance REST API that manages all data operations for the ObsidianList task management application. It provides authenticated endpoints for user registration, login, task CRUD operations, and AI-powered natural language task creation. The backend enforces strict user isolation, ensuring that users can only access their own data. All database operations are performed exclusively in the backend using SQLModel with Neon PostgreSQL - the frontend NEVER has direct database access and communicates solely through these JWT-protected API endpoints.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - User Registration and Authentication (Priority: P1)

A new user wants to create an account and securely log in to access their personalized task dashboard.

**Why this priority**: Authentication is the foundational requirement for all other features. Without user accounts, there can be no multi-user system or data isolation.

**Independent Test**: Can be fully tested by making POST requests to `/auth/signup` and `/auth/login` endpoints and verifying JWT token issuance and validation.

**Acceptance Scenarios**:

1. **Given** an unauthenticated user with valid credentials (username, password), **When** they send POST `/auth/signup`, **Then** the system creates a new user record with hashed password, returns HTTP 201, and issues a JWT token in httpOnly cookie
2. **Given** an existing user with correct credentials, **When** they send POST `/auth/login`, **Then** the system verifies password hash, returns HTTP 200, and issues a JWT token in httpOnly cookie with `user_id` claim
3. **Given** a user with invalid credentials (wrong password), **When** they attempt login, **Then** the system returns HTTP 401 Unauthorized with message "Invalid credentials"
4. **Given** a user with a valid JWT token, **When** they make any protected API request with the token in Authorization header or cookie, **Then** the system extracts `user_id` from the token and allows the request
5. **Given** a user with an expired or invalid JWT token, **When** they attempt any protected API request, **Then** the system returns HTTP 401 Unauthorized with message "Invalid or expired token"

---

### User Story 2 - Task Creation and Retrieval (Priority: P1)

An authenticated user wants to create tasks and view all their tasks in a list.

**Why this priority**: This is the core functionality of the task management app. Without task creation and retrieval, the app has no value.

**Independent Test**: Can be fully tested by authenticating a user, creating tasks via POST `/api/tasks`, and retrieving them via GET `/api/tasks`, then verifying only that user's tasks are returned.

**Acceptance Scenarios**:

1. **Given** an authenticated user, **When** they send POST `/api/tasks` with `{title, description, priority, tags}`, **Then** the system creates a task with the authenticated user's `user_id`, auto-generates an `id`, sets `completed=false`, returns HTTP 201, and includes the created task in response
2. **Given** an authenticated user with existing tasks, **When** they send GET `/api/tasks`, **Then** the system returns HTTP 200 with a JSON array of all tasks where `user_id` matches the authenticated user, ordered by creation date descending
3. **Given** two authenticated users (User A and User B), **When** User A creates tasks and User B sends GET `/api/tasks`, **Then** User B receives ONLY their own tasks, NOT User A's tasks (strict user isolation)
4. **Given** an authenticated user, **When** they create a task with priority="high" and tags=["urgent", "work"], **Then** the system stores priority as "high" (validated enum) and tags as JSON array, returning the task with these fields correctly set
5. **Given** an unauthenticated user (no JWT token), **When** they attempt GET `/api/tasks`, **Then** the system returns HTTP 401 Unauthorized before executing any database query

---

### User Story 3 - Task Update and Deletion (Priority: P1)

An authenticated user wants to edit their existing tasks or delete tasks they no longer need.

**Why this priority**: Users must be able to modify and remove tasks to maintain an accurate task list. This is core CRUD functionality.

**Independent Test**: Can be fully tested by creating a task, updating it via PUT `/api/tasks/{id}`, deleting it via DELETE `/api/tasks/{id}`, and verifying ownership checks.

**Acceptance Scenarios**:

1. **Given** an authenticated user who owns task ID 5, **When** they send PUT `/api/tasks/5` with `{title: "Updated Title", description: "New description"}`, **Then** the system updates ONLY the specified fields, returns HTTP 200 with the updated task
2. **Given** an authenticated user who owns task ID 5, **When** they send DELETE `/api/tasks/5`, **Then** the system deletes the task, returns HTTP 204 No Content
3. **Given** User A who owns task ID 5, **When** User B (different authenticated user) attempts PUT `/api/tasks/5`, **Then** the system returns HTTP 403 Forbidden with message "You do not own this task"
4. **Given** User A who owns task ID 5, **When** User B attempts DELETE `/api/tasks/5`, **Then** the system returns HTTP 403 Forbidden with message "You do not own this task"
5. **Given** an authenticated user, **When** they send PUT `/api/tasks/999` (non-existent ID), **Then** the system returns HTTP 404 Not Found with message "Task not found"

---

### User Story 4 - Task Completion Toggle (Priority: P2)

An authenticated user wants to mark tasks as completed or revert them to pending status, with automatic completion date tracking.

**Why this priority**: Completion tracking is essential for productivity apps but slightly lower priority than core CRUD. The completion date feature adds value but isn't blocking for basic functionality.

**Independent Test**: Can be fully tested by creating a task, toggling completion via PATCH `/api/tasks/{id}/complete`, and verifying `completed` flag and `completion_date` updates.

**Acceptance Scenarios**:

1. **Given** an authenticated user with a pending task (completed=false), **When** they send PATCH `/api/tasks/5/complete`, **Then** the system sets `completed=true`, sets `completion_date` to current UTC date, returns HTTP 200 with updated task
2. **Given** an authenticated user with a completed task (completed=true), **When** they send PATCH `/api/tasks/5/complete` again, **Then** the system toggles back to `completed=false`, clears `completion_date` to null, returns HTTP 200
3. **Given** User A who owns task ID 5, **When** User B attempts PATCH `/api/tasks/5/complete`, **Then** the system returns HTTP 403 Forbidden (ownership check enforced)
4. **Given** an authenticated user, **When** they complete a task and then retrieve it via GET `/api/tasks/5`, **Then** the response includes `completed: true` and `completion_date: "2026-01-09"` (ISO date format)

---

### User Story 5 - AI-Powered Natural Language Task Creation (Priority: P2)

An authenticated user wants to create tasks by typing natural language descriptions like "Urgent: Deploy to production tomorrow" and have the system intelligently extract title, priority, tags, and dates.

**Why this priority**: This is a premium feature that differentiates ObsidianList from competitors. While valuable, it's lower priority than basic manual task creation.

**Independent Test**: Can be fully tested by sending natural language text to POST `/api/ai-assist`, verifying OpenAI parsing, and confirming task creation with extracted fields.

**Acceptance Scenarios**:

1. **Given** an authenticated user, **When** they send POST `/api/ai-assist` with `{message: "Urgent: Deploy new feature to production"}`, **Then** the system uses OpenAI to extract `{title: "Deploy new feature to production", priority: "high", tags: ["urgent", "deployment"]}`, creates the task, returns HTTP 201 with created task and confirmation message
2. **Given** an authenticated user, **When** they send POST `/api/ai-assist` with `{message: "Buy groceries milk eggs bread"}`, **Then** the system extracts `{title: "Buy groceries", description: "milk, eggs, bread", priority: "low", tags: ["shopping"]}` and creates the task
3. **Given** an authenticated user, **When** they send vague input like "Team meeting", **Then** the system creates a task with `{title: "Team meeting", priority: "medium"}` (reasonable defaults) and returns it
4. **Given** an unauthenticated user, **When** they attempt POST `/api/ai-assist`, **Then** the system returns HTTP 401 Unauthorized (JWT protection enforced)
5. **Given** an authenticated user, **When** the OpenAI API fails (timeout, quota exceeded), **Then** the system returns HTTP 503 Service Unavailable with message "AI assistant temporarily unavailable" and logs the error

---

### User Story 6 - Single Task Retrieval (Priority: P3)

An authenticated user wants to retrieve the full details of a specific task by ID (useful for frontend detail views).

**Why this priority**: While useful for UI detail pages, this is lower priority because the list endpoint provides sufficient data for most use cases.

**Independent Test**: Can be fully tested by creating a task and retrieving it via GET `/api/tasks/{id}`, verifying ownership checks and response structure.

**Acceptance Scenarios**:

1. **Given** an authenticated user who owns task ID 5, **When** they send GET `/api/tasks/5`, **Then** the system returns HTTP 200 with the complete task object including all fields (id, title, description, completed, priority, completion_date, tags, user_id, created_at, updated_at)
2. **Given** User A who owns task ID 5, **When** User B attempts GET `/api/tasks/5`, **Then** the system returns HTTP 403 Forbidden (ownership enforced)
3. **Given** an authenticated user, **When** they send GET `/api/tasks/999` (non-existent ID), **Then** the system returns HTTP 404 Not Found

---

### Edge Cases

- **Concurrent Updates**: What happens when two clients update the same task simultaneously? Use database-level optimistic locking (check `updated_at` field) or last-write-wins strategy. Return HTTP 409 Conflict if version mismatch detected.
- **SQL Injection**: What if malicious input contains SQL syntax? SQLModel uses parameterized queries automatically preventing injection. Validate all inputs with Pydantic schemas before database operations.
- **JWT Token Expiration During Request**: What if token expires mid-request? Middleware validates token before request enters handler. If expired, immediate 401 response before any database queries.
- **Database Connection Loss**: What happens if Neon DB becomes unreachable? Implement connection retry logic (3 attempts with exponential backoff). Return HTTP 503 Service Unavailable with "Database temporarily unavailable" message.
- **OpenAI API Rate Limiting**: What if too many AI assist requests hit OpenAI quota? Implement backend rate limiting (max 10 AI requests per user per minute). Return HTTP 429 Too Many Requests with "AI assistant rate limit exceeded" message.
- **Extremely Long Task Titles**: What if user submits 10,000 character title? Pydantic schema validation enforces max_length=200 for title, max_length=2000 for description. Return HTTP 422 Unprocessable Entity with validation error details.
- **Invalid Priority Values**: What if client sends priority="super-urgent"? Pydantic enum validation enforces only ["low", "medium", "high"]. Return HTTP 422 with "Invalid priority value" message.
- **Malformed JSON**: What if request body is invalid JSON? FastAPI automatically parses JSON and returns HTTP 422 with detailed parsing error.
- **Empty Tags Array vs Null**: How to handle tags field? Accept both `tags: []` (empty array) and `tags: null` (no tags). Store as JSON null if empty. Frontend displays as "No tags".
- **User ID Injection Attack**: What if malicious client tries to pass `user_id` in request body? Always extract `user_id` from verified JWT token, NEVER from request body. Explicitly reject any `user_id` field in request payload.

## Requirements *(mandatory)*

### Functional Requirements

**Database Models:**

- **FR-001**: System MUST define a User model with fields: `id` (integer, primary key, auto-increment), `username` (string, unique, indexed), `hashed_password` (string), `created_at` (datetime, auto-set on creation)
- **FR-002**: System MUST define a Task model with fields: `id` (integer, primary key, auto-increment), `title` (string, max 200 characters, required), `description` (string, max 2000 characters, nullable), `completed` (boolean, default false), `priority` (enum ["low", "medium", "high"], default "low"), `completion_date` (date, nullable), `tags` (JSON array of strings, nullable), `user_id` (integer, foreign key to User.id, indexed, required), `created_at` (datetime, auto-set), `updated_at` (datetime, auto-update on modification)
- **FR-003**: Task model MUST enforce foreign key constraint to User model ensuring referential integrity (orphaned tasks impossible)
- **FR-004**: System MUST define a SQLModel relationship where User has `tasks: list[Task]` relationship and Task has `owner: User` relationship enabling bidirectional navigation

**Database Connection:**

- **FR-005**: System MUST connect to Neon PostgreSQL database using connection string from `DATABASE_URL` environment variable (backend only - NEVER exposed to frontend)
- **FR-006**: System MUST create a SQLModel engine with connection pooling (pool size 5-20 connections depending on expected load)
- **FR-007**: System MUST create a session maker factory that generates database sessions for each request
- **FR-008**: System MUST implement async database support for non-blocking I/O operations
- **FR-009**: System MUST initialize database tables on application startup by calling `SQLModel.metadata.create_all(engine)`
- **FR-010**: System MUST handle database connection failures gracefully, retrying up to 3 times with exponential backoff (1s, 2s, 4s delays)

**Authentication:**

- **FR-011**: System MUST provide POST `/auth/signup` endpoint accepting `{username, password}` in request body
- **FR-012**: Signup endpoint MUST validate username is unique (no existing user with same username)
- **FR-013**: Signup endpoint MUST hash passwords using Better Auth bcrypt with salt before storing (NEVER store plaintext passwords)
- **FR-014**: Signup endpoint MUST create user record in database and return HTTP 201 Created with JWT token
- **FR-015**: System MUST provide POST `/auth/login` endpoint accepting `{username, password}` in request body
- **FR-016**: Login endpoint MUST verify username exists and password hash matches stored hash
- **FR-017**: Login endpoint MUST return HTTP 200 OK with JWT token on successful authentication
- **FR-018**: Login endpoint MUST return HTTP 401 Unauthorized with message "Invalid credentials" on failed authentication
- **FR-019**: Both signup and login MUST set JWT token in httpOnly cookie (prevents XSS attacks) with secure flag in production
- **FR-020**: JWT tokens MUST include `user_id` claim and expiration time (default 24 hours from issuance)
- **FR-021**: JWT tokens MUST be signed with `BETTER_AUTH_SECRET` from environment variable (shared with frontend for verification)

**JWT Middleware:**

- **FR-022**: System MUST implement JWT verification middleware that runs before ALL protected endpoints
- **FR-023**: Middleware MUST extract JWT token from `Authorization: Bearer <token>` header OR httpOnly cookie
- **FR-024**: Middleware MUST verify token signature using `BETTER_AUTH_SECRET`
- **FR-025**: Middleware MUST check token expiration and reject expired tokens with HTTP 401
- **FR-026**: Middleware MUST extract `user_id` claim from verified token
- **FR-027**: Middleware MUST inject `current_user_id` into request context as a FastAPI dependency
- **FR-028**: Middleware MUST return HTTP 401 Unauthorized with message "Authentication required" if token missing
- **FR-029**: Middleware MUST return HTTP 401 Unauthorized with message "Invalid or expired token" if token verification fails

**User Isolation:**

- **FR-030**: Every database query for tasks MUST filter by `user_id = current_user_id` extracted from JWT
- **FR-031**: System MUST NEVER accept `user_id` from client request body or query parameters (CRITICAL security requirement)
- **FR-032**: All task read operations (GET endpoints) MUST include `WHERE user_id = current_user_id` clause
- **FR-033**: All task write operations (POST/PUT/DELETE/PATCH) MUST verify task ownership by checking `task.user_id == current_user_id` before allowing modification
- **FR-034**: System MUST return HTTP 403 Forbidden with message "You do not own this task" if ownership check fails

**Task CRUD Endpoints:**

- **FR-035**: System MUST provide GET `/api/tasks` endpoint that returns all tasks for authenticated user
- **FR-036**: GET `/api/tasks` MUST return HTTP 200 with JSON array of tasks ordered by `created_at` descending (newest first)
- **FR-037**: GET `/api/tasks` MUST filter results to only include tasks where `user_id = current_user_id`
- **FR-038**: System MUST provide POST `/api/tasks` endpoint accepting `{title, description?, priority?, tags?}` request body
- **FR-039**: POST `/api/tasks` MUST validate title is non-empty and <= 200 characters
- **FR-040**: POST `/api/tasks` MUST validate priority is one of ["low", "medium", "high"] if provided (default "low")
- **FR-041**: POST `/api/tasks` MUST validate tags is an array of strings if provided (max 10 tags, each max 30 characters)
- **FR-042**: POST `/api/tasks` MUST set `user_id` to `current_user_id` from JWT (NEVER from request body)
- **FR-043**: POST `/api/tasks` MUST set `completed=false`, `completion_date=null` on creation
- **FR-044**: POST `/api/tasks` MUST return HTTP 201 Created with the created task object including auto-generated `id`
- **FR-045**: System MUST provide GET `/api/tasks/{id}` endpoint that returns a single task by ID
- **FR-046**: GET `/api/tasks/{id}` MUST verify `task.user_id == current_user_id` (ownership check)
- **FR-047**: GET `/api/tasks/{id}` MUST return HTTP 200 with task object if owned by current user
- **FR-048**: GET `/api/tasks/{id}` MUST return HTTP 403 Forbidden if task owned by different user
- **FR-049**: GET `/api/tasks/{id}` MUST return HTTP 404 Not Found if task ID does not exist
- **FR-050**: System MUST provide PUT `/api/tasks/{id}` endpoint accepting `{title?, description?, priority?, tags?}` for partial updates
- **FR-051**: PUT `/api/tasks/{id}` MUST verify task ownership before allowing update
- **FR-052**: PUT `/api/tasks/{id}` MUST update only the fields provided in request body (partial update support)
- **FR-053**: PUT `/api/tasks/{id}` MUST update `updated_at` timestamp automatically
- **FR-054**: PUT `/api/tasks/{id}` MUST return HTTP 200 with updated task object
- **FR-055**: System MUST provide DELETE `/api/tasks/{id}` endpoint
- **FR-056**: DELETE `/api/tasks/{id}` MUST verify task ownership before allowing deletion
- **FR-057**: DELETE `/api/tasks/{id}` MUST permanently remove task from database
- **FR-058**: DELETE `/api/tasks/{id}` MUST return HTTP 204 No Content on successful deletion
- **FR-059**: System MUST provide PATCH `/api/tasks/{id}/complete` endpoint for toggling completion status
- **FR-060**: PATCH `/api/tasks/{id}/complete` MUST verify task ownership before allowing toggle
- **FR-061**: PATCH `/api/tasks/{id}/complete` MUST toggle `completed` field (true→false or false→true)
- **FR-062**: PATCH `/api/tasks/{id}/complete` MUST set `completion_date` to current UTC date when marking completed=true
- **FR-063**: PATCH `/api/tasks/{id}/complete` MUST clear `completion_date` to null when marking completed=false
- **FR-064**: PATCH `/api/tasks/{id}/complete` MUST return HTTP 200 with updated task object

**AI Task Assistant:**

- **FR-065**: System MUST provide POST `/api/ai-assist` endpoint accepting `{message}` request body
- **FR-066**: AI assist endpoint MUST require JWT authentication (protected like all task endpoints)
- **FR-067**: AI assist endpoint MUST send user's natural language message to OpenAI Agents SDK for parsing
- **FR-068**: System MUST configure OpenAI agent with system prompt: "Extract task details from user messages. Output JSON: {title, description?, priority: 'low'|'medium'|'high', tags: list}. Infer priority from urgency keywords: urgent/asap/critical→high, important/soon→medium, default→low."
- **FR-069**: System MUST extract structured task data from OpenAI response: title (required), description (optional), priority (default "low"), tags (default empty array)
- **FR-070**: System MUST create a task using extracted data with `user_id = current_user_id`
- **FR-071**: AI assist endpoint MUST return HTTP 201 Created with created task and confirmation message like "✓ Created: [title] (Priority: [priority])"
- **FR-072**: System MUST implement rate limiting for AI assist endpoint (max 10 requests per user per minute)
- **FR-073**: AI assist endpoint MUST return HTTP 429 Too Many Requests if rate limit exceeded
- **FR-074**: AI assist endpoint MUST handle OpenAI API failures gracefully, returning HTTP 503 Service Unavailable with message "AI assistant temporarily unavailable"
- **FR-075**: System MUST log all OpenAI API calls (request, response, duration) for debugging and quota monitoring

**Error Handling:**

- **FR-076**: System MUST return HTTP 400 Bad Request for malformed request bodies with detailed validation errors
- **FR-077**: System MUST return HTTP 401 Unauthorized for missing or invalid authentication tokens
- **FR-078**: System MUST return HTTP 403 Forbidden for valid authentication but insufficient permissions (e.g., accessing another user's task)
- **FR-079**: System MUST return HTTP 404 Not Found for non-existent resources (invalid task IDs)
- **FR-080**: System MUST return HTTP 422 Unprocessable Entity for validation failures (invalid enums, field constraints violated)
- **FR-081**: System MUST return HTTP 429 Too Many Requests for rate limit violations
- **FR-082**: System MUST return HTTP 500 Internal Server Error for unexpected server failures with generic message (no sensitive details leaked)
- **FR-083**: System MUST return HTTP 503 Service Unavailable for database connection failures or external service (OpenAI) unavailability
- **FR-084**: All error responses MUST include consistent JSON structure: `{error: string, detail?: string, status_code: number}`
- **FR-085**: System MUST log all errors (500/503 level) with stack traces for debugging while returning sanitized messages to clients

**Security:**

- **FR-086**: System MUST enforce HTTPS in production (reject HTTP connections)
- **FR-087**: System MUST configure CORS to whitelist only approved frontend origins (no wildcard `*` in production)
- **FR-088**: System MUST set security headers: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `X-XSS-Protection: 1; mode=block`
- **FR-089**: System MUST sanitize all user inputs to prevent XSS attacks (Pydantic validation handles this automatically)
- **FR-090**: System MUST use parameterized SQL queries only (SQLModel ensures this automatically)
- **FR-091**: System MUST NEVER log sensitive data (passwords, JWT tokens, API keys) in application logs
- **FR-092**: System MUST use environment variables for all secrets (DATABASE_URL, BETTER_AUTH_SECRET, OPENAI_API_KEY) - NEVER hardcode
- **FR-093**: System MUST validate all environment variables are present on startup, failing fast with clear error if missing

**Performance:**

- **FR-094**: System MUST respond to authenticated GET `/api/tasks` requests in under 200ms for datasets up to 1000 tasks
- **FR-095**: System MUST respond to POST `/api/tasks` (creation) in under 100ms
- **FR-096**: System MUST handle 100 concurrent authenticated requests without degradation
- **FR-097**: System MUST implement database connection pooling to reuse connections efficiently
- **FR-098**: System MUST use database indexes on frequently queried fields (user_id, created_at)

**API Documentation:**

- **FR-099**: System MUST auto-generate OpenAPI (Swagger) documentation accessible at `/docs` endpoint
- **FR-100**: OpenAPI docs MUST include detailed descriptions, request/response schemas, and example payloads for all endpoints
- **FR-101**: OpenAPI docs MUST document authentication requirements (JWT Bearer token)

### Key Entities

- **User**: Represents an authenticated account with username and hashed password. Owns multiple tasks. Identified by unique integer ID.
- **Task**: Represents a todo item with title, description, completion status, priority level, completion date, and tags. Belongs to exactly one user via foreign key relationship.
- **JWT Token**: Authentication credential containing user_id claim and expiration time. Issued on signup/login, verified on every protected request.
- **Session**: Database connection session created per request for executing queries. Managed by SQLModel session maker.

### Reusable Intelligence Requirements

**MUST reference these skills** (for +200 bonus points):

- **sqlmodel-schema-skill**: Defines User and Task SQLModel models with proper field types, validators, and relationships
- **neon-db-connection-skill**: Manages Neon PostgreSQL connection, engine creation, session factory, and connection pooling
- **better-auth-skill**: Implements Better Auth integration for password hashing, JWT token creation, and token verification
- **jwt-security-skill**: Provides JWT verification middleware, user_id extraction, and dependency injection for FastAPI routes
- **user-isolation-skill**: Enforces user-scoped queries, ownership verification, and prevents cross-user data access
- **fastapi-endpoint-skill**: Generates FastAPI route handlers for all CRUD operations with proper status codes and error handling
- **openai-agents-assistant-skill**: Integrates OpenAI Agents SDK for natural language task parsing and field extraction

**MUST delegate to these subagents**:

- **backend-dev-subagent**: Implements FastAPI application structure, routes, dependencies, and Pydantic schemas
- **reviewer-security-subagent**: Validates JWT verification on all endpoints, user_id filtering in queries, no SQL injection vulnerabilities, no hardcoded secrets

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully register a new account and receive a valid JWT token within 500ms
- **SC-002**: Users can log in with correct credentials and receive a JWT token within 300ms
- **SC-003**: Authenticated users can create a task and receive the created task object with auto-generated ID within 200ms
- **SC-004**: Authenticated users can retrieve their task list (up to 100 tasks) within 150ms
- **SC-005**: System successfully blocks cross-user access attempts 100% of the time (User A cannot read/modify User B's tasks)
- **SC-006**: System rejects 100% of unauthenticated requests to protected endpoints with HTTP 401
- **SC-007**: System rejects 100% of requests with invalid/expired JWT tokens with HTTP 401
- **SC-008**: AI assistant successfully parses natural language input and creates tasks with correct priority inference 90%+ of the time
- **SC-009**: System handles 100 concurrent authenticated requests without errors or response time degradation beyond 2x normal
- **SC-010**: Database connection failures trigger automatic retry and recover within 10 seconds 95% of the time
- **SC-011**: All API endpoints return responses within 500ms at the 95th percentile under normal load
- **SC-012**: System maintains zero SQL injection vulnerabilities when tested with automated security scanners (SQLMap, OWASP ZAP)
- **SC-013**: OpenAPI documentation at `/docs` accurately reflects all endpoints and schemas, validated by automated schema validation
- **SC-014**: System logs zero sensitive data (passwords, tokens) in application logs, verified by log auditing
- **SC-015**: System successfully processes 10,000 task operations per hour without database connection pool exhaustion

## Assumptions

- **Assumption 1**: The `DATABASE_URL` environment variable will be provided with a valid Neon PostgreSQL connection string in format: `postgresql://user:password@host:port/database`
- **Assumption 2**: The `BETTER_AUTH_SECRET` environment variable will be a strong random string (minimum 32 characters) shared between backend and frontend for JWT signing/verification
- **Assumption 3**: The `OPENAI_API_KEY` environment variable will be provided with a valid OpenAI API key with sufficient quota for expected usage
- **Assumption 4**: The backend will run on a server with Python 3.11+ installed
- **Assumption 5**: The frontend will send JWT tokens in `Authorization: Bearer <token>` header format for API requests
- **Assumption 6**: The backend will be deployed behind a reverse proxy (Nginx, Caddy) or cloud service (Railway, Render) that handles TLS/SSL termination
- **Assumption 7**: OpenAI API availability is assumed to be 99%+ uptime; temporary failures are acceptable and handled gracefully
- **Assumption 8**: User registration does not require email verification or additional security steps (email verification can be added in future iteration)
- **Assumption 9**: The maximum expected number of concurrent users is 1,000 (database connection pool sized accordingly)
- **Assumption 10**: Task data is not considered highly sensitive (no encryption at rest required beyond database-level encryption)

## Out of Scope

The following are explicitly NOT part of this feature:

- **Email Verification**: Confirming user email addresses during registration (future security enhancement)
- **Password Reset Flow**: "Forgot password" functionality with email-based reset links (separate feature)
- **User Profile Management**: Endpoints for updating username, password, or profile settings (separate feature)
- **Task Sharing/Collaboration**: Allowing users to share tasks with other users or create team workspaces (Phase 3 feature)
- **Task Filtering/Sorting Endpoints**: Backend support for filtering by priority/status, sorting by date/priority (can be added incrementally)
- **Task Search Endpoint**: Full-text search across task titles/descriptions (future enhancement)
- **File Attachments**: Uploading files/images to tasks (separate feature)
- **Task Due Dates**: Only completion_date is tracked; due dates with reminders are out of scope
- **Recurring Tasks**: Automatically creating tasks on a schedule (future enhancement)
- **Task History/Audit Log**: Tracking all changes to tasks over time (future enhancement)
- **Admin Panel**: Administrative endpoints for user management, system monitoring (separate feature)
- **Rate Limiting Infrastructure**: Global rate limiting beyond AI assistant endpoint (future DevOps feature)
- **Analytics/Metrics Endpoints**: Aggregated statistics for dashboards (separate backend feature)
- **WebSocket/Real-Time Updates**: Task changes pushed to clients instantly (future enhancement)
- **Bulk Operations**: Endpoints for bulk task creation, bulk deletion, bulk status updates (future enhancement)
- **API Versioning**: v2 API with breaking changes (future consideration)

## Dependencies

- **Constitution v1.2.0**: Requires CRITICAL architectural rule that frontend NEVER connects to Neon DB directly (backend-only access)
- **Neon PostgreSQL Database**: Active Neon project with connection string and sufficient storage/query quota
- **OpenAI API Account**: Valid API key with GPT-4o or GPT-4o-mini access and sufficient token quota
- **Better Auth Library**: Better Auth Python package with JWT plugin for authentication
- **SQLModel Library**: SQLModel package for ORM functionality
- **FastAPI Framework**: FastAPI package for building REST API
- **Python 3.11+**: Runtime environment with async support
- **Environment Variables**: `DATABASE_URL`, `BETTER_AUTH_SECRET`, `OPENAI_API_KEY` must be configured before startup
- **Frontend Application**: ObsidianList frontend (Next.js) must be deployed and configured to make API calls to this backend

## Notes

- **Security First**: This backend is the ONLY component with database access. Strict enforcement of JWT verification and user isolation is non-negotiable. Any endpoint that skips authentication or user_id filtering is a critical security violation.
- **Neon DB Backend Exclusive**: As per constitutional requirement, the frontend MUST NEVER have direct database access. All data operations flow through these authenticated API endpoints.
- **Error Message Philosophy**: Return helpful error messages to authenticated users (e.g., "Task not found") but generic messages to unauthenticated users (e.g., "Authentication required") to avoid information leakage.
- **AI Assistant is Optional**: The AI assist feature enhances UX but is not critical. If OpenAI API is unavailable, users can still create tasks manually via POST `/api/tasks`.
- **Database Indexes Critical**: The `user_id` field must be indexed for performance. Querying 10,000+ tasks without an index would cause unacceptable slowdowns.
- **Connection Pooling Size**: Pool size should be tuned based on deployment environment. Railway/Render free tiers may limit connections; adjust pool_size accordingly.
- **JWT Expiration Strategy**: 24-hour token expiration balances security (short-lived tokens) and UX (don't force frequent re-login). Refresh token rotation can be added in future.
- **CORS Configuration**: In development, allow localhost:3000. In production, whitelist only the deployed Vercel frontend URL.
- **OpenAPI Docs Accessibility**: The `/docs` endpoint should be publicly accessible for developer convenience but can be disabled in production for security if desired.
