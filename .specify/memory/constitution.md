<!--
SYNC IMPACT REPORT
==================
Version Change: 1.1.0 → 1.2.0 (ObsidianList branding, cyberpunk aesthetic, landing page, AI assistant, CRITICAL database architecture rule)
Modified Principles:
  - Reusable Intelligence Architecture (Principle III) - Added AI assistant skill
  - Technology Stack - Added OpenAI Agents SDK + CRITICAL Neon DB access rule
Modified Sections:
  - Phase 2: Full-Stack Web Application Additions
    - Added: App Branding (ObsidianList)
    - Added: Mandatory Dark Cyberpunk Aesthetic Theme (detailed design system)
    - Added: Public Landing Page Requirements (hero, how it works, CTA, specs, footer)
    - Expanded: Database & Persistence (added priority, completion_date, tags fields)
    - Expanded: Advanced Dashboard (stats, filters, search, sort, inline edit/delete)
    - Added: AI Task Assistant (OpenAI Agents SDK integration)
    - Updated: Scope & Deliverables (Vercel deployment, monorepo structure)
    - **CRITICAL**: Added "CRITICAL ARCHITECTURAL RULE - Neon Database Access" section
      - Frontend MUST NEVER connect directly to Neon PostgreSQL
      - DATABASE_URL environment variable BACKEND ONLY
      - All database operations EXCLUSIVELY in FastAPI backend via SQLModel
      - Frontend communicates ONLY through REST API (JWT protected)
      - Code reviews MUST reject database imports in frontend/
  - Phase 2 Reusable Intelligence Assets
    - Added: AI Assistant Skill (natural language task parsing)
    - Added: Landing Page Skills (landing-hero, how-it-works, cta-section, specs-image, footer)
    - Added: Dashboard Skills (task-stats, priority-filter, task-search, task-sort, task-edit-delete)
    - Added: Theme Skill (obsidian-theme for consistent dark aesthetic)

Templates Requiring Updates:
  ⚠ plan-template.md - Add database architecture rule (frontend NEVER connects to DB)
  ⚠ spec-template.md - Add UI/UX requirements template + database access constraints
  ⚠ tasks-template.md - Add frontend component and AI integration task categories
  ✅ constitution.md - Updated with comprehensive ObsidianList requirements + database rule

Follow-up TODOs:
  - Update plan-template.md with database architecture constraints
  - Update spec-template.md with frontend-backend separation requirements
  - Update tasks-template.md with API integration task types
  - Create/validate all new Phase 2 skills referenced
  - Ensure reviewer-security skill enforces no frontend database access
-->

# Evolution of Todo - Constitution

## Core Principles

### I. Spec-Driven Development Only

**MUST** generate all code exclusively through spec-driven development using Claude Code. No manual coding permitted.

**Rationale**: Ensures reproducibility, traceability, and alignment with architectural intent. All code changes originate from refined specifications, creating a complete audit trail from requirements to implementation.

**Enforcement**:
- Reject any manual code submissions
- All features begin with `/sp.specify` command
- Refine specifications when output deviates from requirements
- Document all spec iterations in PHRs (Prompt History Records)

### II. Clean Code Standards (PEP 8 Compliance)

**MUST** adhere strictly to PEP 8 style guide with comprehensive type hints and modular class design.

**Requirements**:
- Type hints for all function signatures: `def add_task(title: str, description: str) -> int`
- Docstrings (Google style) for all public functions and classes
- Maximum line length: 88 characters (Black formatter standard)
- Modular classes with single responsibility (e.g., `TodoManager`, `CLIParser`, `DisplayFormatter`)
- Descriptive variable names: `task_id` not `tid`, `completed_tasks` not `ct`

**Rationale**: Maintains code readability, enables static type checking with mypy, and ensures consistency across the evolving codebase from Phase I (console) to Phase II (cloud-native AI).

**Enforcement**:
- Pre-commit hooks run Black, isort, mypy
- CI/CD pipeline fails on type errors or formatting violations
- Code reviews verify docstring completeness

### III. Reusable Intelligence Architecture

**MUST** leverage reusable skills and subagents for all operations to maximize modularity and earn bonus points.

**Required Skills** (reference these in all specs):
- `@scales/task-crud-skill.md` - All CRUD operations (add, delete, update, view, mark complete)
- `@scales/cli-parser-skill.md` - Command parsing and input routing
- `@scales/error-validation-skill.md` - Input validation and error handling
- `@scales/display-formatter-skill.md` - Console output formatting

**Required Subagents**:
- `@agents/domain-expert.md` - Logic review and domain modeling validation
- `@agents/reviewer.md` - Constitution compliance checks and code quality review

**Rationale**: Shifts role to system architect. Reusable intelligence components accelerate Phase II evolution and unlock +200 bonus points. Each skill encapsulates domain logic that can be adapted for API/web/mobile without rewriting.

**Enforcement**:
- All feature specs **MUST** reference applicable skills in Requirements section
- Reviewer subagent validates skill usage before implementation
- ADRs document architectural decisions about skill composition

### IV. User-Centric CLI Design

**MUST** prioritize intuitive user experience with clear prompts, helpful error messages, and progressive enhancement.

**Requirements**:
- Interactive prompts guide users: "Enter task title (or 'quit' to exit):"
- Error messages include actionable guidance: "Task ID 10 not found. Current tasks: 1-5. Use 'view' to see all."
- Command format examples shown on startup
- Consistent command structure: `<verb> <noun> [options]`
- **Bonus Preparation**: Design string literals for easy Urdu localization (+100 points)

**Examples**:
- Add: `add Buy milk - From grocery store`
- View: `view` or `view all` or `view completed`
- Complete: `complete 3`
- Quit: `quit` or `exit`

**Rationale**: Non-technical users should succeed on first attempt. Clear UX reduces support burden and enables future voice interface integration.

**Enforcement**:
- User acceptance testing scenarios in spec.md verify intuitive flows
- Error messages reviewed for clarity before implementation
- CLI prompts follow consistent tone (friendly, concise, action-oriented)

### V. Comprehensive Error Handling (Zero Crashes)

**MUST** validate all inputs and handle errors gracefully using `error-validation-skill.md`. No unhandled exceptions permitted.

**Requirements**:
- Validate task IDs exist before operations: `validate_task_id(task_id, tasks)`
- Validate titles non-empty: `validate_title(title)`
- Catch and convert exceptions to user-friendly messages
- Use try/except blocks with specific exception types (avoid bare `except:`)
- Log errors for debugging but show simplified messages to users

**Error Response Format**:
```
❌ Error: <What went wrong>
💡 Tip: <How to fix it>
```

**Rationale**: Maintains trust through reliability. Robustness in Phase I establishes patterns for API error handling in Phase II (HTTP status codes, error response schemas).

**Enforcement**:
- Integration tests verify error paths (invalid IDs, empty inputs, edge cases)
- Code reviews check for unhandled exceptions
- Error validation skill referenced in all CRUD operations

### VI. Test-Driven Development Discipline

**MUST** follow Red-Green-Refactor cycle when tests are explicitly requested in specifications.

**TDD Flow** (only when specs include test requirements):
1. **Red**: Write failing tests first (contract, integration, unit as specified)
2. **User Approval**: Confirm tests accurately reflect acceptance criteria
3. **Verify Failure**: Run tests, ensure they fail for the right reasons
4. **Green**: Implement minimum code to pass tests
5. **Refactor**: Clean up while maintaining green tests

**Test Organization**:
```
tests/
├── contract/       # API/CLI contract tests (interfaces)
├── integration/    # Multi-component workflows
└── unit/           # Individual function tests
```

**Rationale**: TDD prevents regression, documents expected behavior, and enables confident refactoring during Phase II evolution (database migration, API layer addition).

**Note**: Tests are **OPTIONAL** - only include when feature specifications explicitly request them. Many console apps may skip formal tests in favor of manual validation.

**Enforcement**:
- Tasks.md includes test tasks only if spec.md requests testing
- CI/CD runs test suite on every commit (when tests exist)
- Coverage reports identify untested critical paths (when tests exist)

## Reusable Intelligence Assets

All skills are located in `.claude/skills/` and **MUST** be referenced in specifications to enforce modularity and qualify for +200 bonus points.

### Task CRUD Skill
- **File**: `.claude/skills/task-crud/task-crud-skill.md`
- **Responsibility**: In-memory task storage (list of dicts), CRUD operations, auto-incrementing IDs
- **Functions**: `add_task()`, `delete_task()`, `update_task()`, `mark_complete()`, `get_all_tasks()`, `get_task()`
- **Phase II Evolution**: Swap storage backend to PostgreSQL/Firestore without changing interfaces

### CLI Parser Skill
- **File**: `.claude/skills/cli-parser/cli-parser-skill.md`
- **Responsibility**: Parse raw input into structured commands
- **Format**: Returns `{'command': str, 'args': dict}`
- **Phase II Evolution**: Add REST API endpoints while maintaining CLI parity

### Error Validation Skill
- **File**: `.claude/skills/error-validation/error-validation-skill.md`
- **Responsibility**: Input validation, user-friendly error messages
- **Functions**: `validate_task_id()`, `validate_title()`
- **Phase II Evolution**: Extend to API request validation (JSON schemas, auth checks)

### Display Formatter Skill
- **File**: `.claude/skills/display-formatter/display-formatter-skill.md`
- **Responsibility**: Format task lists for console output
- **Format**: Checkbox-style `[X]` or `[ ]`, ID, title, description
- **Phase II Evolution**: Generate JSON/HTML responses for web UI

## Phase 2 Reusable Intelligence Assets

All Phase 2 skills and subagents **MUST** be referenced in Phase 2 feature specifications to qualify for +200 bonus points.

### Authentication & Database Skills

### Better Auth Skill
- **File**: `.claude/skills/better-auth/better-auth-skill.md`
- **Responsibility**: Better Auth integration with JWT plugin, user authentication/authorization
- **Functions**:
  - `verify_jwt(token: str) -> dict` - Validate JWT signature and extract claims using Better Auth
  - `get_current_user(token: str) -> User` - Extract and return authenticated user from JWT
  - `create_access_token(user_id: int) -> str` - Generate JWT using Better Auth
  - `hash_password(password: str) -> str` - Hash password using Better Auth's bcrypt
  - `verify_password(plain: str, hashed: str) -> bool` - Verify password against hash
- **Integration**: FastAPI dependency injection in all protected endpoints
- **Security**: httpOnly cookies, JWT verification on every request, user_id isolation

### JWT Security Skill
- **File**: `.claude/skills/jwt-security/jwt-security-skill.md`
- **Responsibility**: JWT verification middleware, security best practices enforcement
- **Functions**:
  - `verify_request_token(request: Request) -> int` - Extract and verify JWT from request headers/cookies
  - `enforce_user_isolation(task_user_id: int, current_user_id: int)` - Prevent cross-user access
  - `create_secure_cookie(token: str) -> dict` - Generate httpOnly cookie config
- **Checks**: Token expiration, signature validity, user_id extraction, CSRF protection

### User Isolation Skill
- **File**: `.claude/skills/user-isolation/user-isolation-skill.md`
- **Responsibility**: Ensure all database queries filter by authenticated user_id
- **Functions**:
  - `get_user_tasks(user_id: int, session: Session) -> list[Task]` - Fetch tasks for specific user only
  - `verify_task_ownership(task_id: int, user_id: int, session: Session) -> bool` - Check task belongs to user
  - `filter_by_user(query: Select, user_id: int) -> Select` - Add user_id filter to any query
- **Enforcement**: Code reviews reject queries without user_id filter

### SQLModel Schema Skill
- **File**: `.claude/skills/sqlmodel-schema/sqlmodel-schema-skill.md`
- **Responsibility**: Define User and Task models with proper relationships and validation
- **Models**: User (id, username, hashed_password, tasks relationship), Task (with priority, tags, completion_date)
- **Validation**: Pydantic validators for priority enum, tag count limits, title length

### Neon DB Connection Skill
- **File**: `.claude/skills/neon-db-connection/neon-db-connection-skill.md`
- **Responsibility**: Neon PostgreSQL connection management, session lifecycle
- **Functions**:
  - `get_session() -> Session` - Context manager for database sessions
  - `init_db()` - Create all tables from SQLModel schemas
  - `test_connection() -> bool` - Health check for database connectivity
- **Configuration**: Reads `DATABASE_URL` from environment, manages connection pooling

### UI/UX & Theme Skills

### Obsidian Theme Skill
- **File**: `.claude/skills/obsidian-theme/obsidian-theme-skill.md`
- **Responsibility**: Core dark theme generator with design tokens and Tailwind config
- **Exports**:
  - Color palette constants (`COLORS.black`, `COLORS.violet500`, etc.)
  - Tailwind theme extension object
  - CSS custom properties for runtime theming
  - Component style presets (buttons, cards, inputs)
- **Consistency**: All components reference this skill for styling

### Landing Hero Skill
- **File**: `.claude/skills/landing-hero/landing-hero-skill.md`
- **Responsibility**: Premium hero section with gradient "ObsidianList" text and cyberpunk background
- **Components**:
  - `HeroSection` - Full-height hero with animated background
  - `GradientText` - Violet gradient text effect component
  - `CTAButton` - Primary call-to-action button with glow
- **Accessibility**: Semantic HTML, ARIA labels, keyboard navigation

### How It Works Section Skill
- **File**: `.claude/skills/how-it-works-section/how-it-works-section-skill.md`
- **Responsibility**: Explains ObsidianList task management flow in elegant dark cards
- **Components**:
  - `HowItWorksSection` - 4-card grid layout
  - `FeatureCard` - Individual feature card with icon, heading, description
- **Content**: AI natural language, advanced organization, real-time stats, secure multi-user

### CTA Section Skill
- **File**: `.claude/skills/cta-section/cta-section-skill.md`
- **Responsibility**: Prominent call-to-action section to drive signups
- **Components**:
  - `CTASection` - Centered layout with heading + button
  - Heading: "Ready to Organize in the Shadows?"
  - Social proof elements (optional)

### Specs Image Section Skill
- **File**: `.claude/skills/specs-image-section/specs-image-section-skill.md`
- **Responsibility**: Displays feature specifications with premium dashboard screenshot/mockup
- **Components**:
  - `SpecsImageSection` - Image + bullet list layout
  - Feature highlights with checkmarks (dark mode, search, keyboard shortcuts, etc.)

### Footer Skill
- **File**: `.claude/skills/footer/footer-skill.md`
- **Responsibility**: Dark footer with navigation and branding
- **Components**:
  - `Footer` - Multi-column layout (logo, links, social icons)
  - Copyright: "© 2026 ObsidianList. Your Second Brain in the Dark."

### Dashboard Skills

### Sidebar Skill
- **File**: `.claude/skills/sidebar/sidebar-skill.md`
- **Responsibility**: Dashboard sidebar with username and logout slider
- **Components**:
  - `Sidebar` - Collapsible navigation panel
  - `UserProfile` - Username display + logout button
  - Mobile: Hamburger menu, slide-in animation

### Add Task Box Skill
- **File**: `.claude/skills/add-task-box/add-task-box-skill.md`
- **Responsibility**: Modal or inline box for creating tasks with all advanced fields
- **Components**:
  - `AddTaskModal` - Form with title, description, priority, status, tags, completion date
  - `TagInput` - Chip-based tag entry component
  - `PriorityDropdown` - Low/Medium/High selector with badges
- **Validation**: Title required, priority enum, tags unique, max 10 tags

### Task Stats Skill
- **File**: `.claude/skills/task-stats/task-stats-skill.md`
- **Responsibility**: Dashboard counters for pending, completed, and high-priority tasks
- **Components**:
  - `TaskStatsRow` - 3-card grid layout
  - `StatCard` - Individual counter card (number + label + icon)
- **Data**: Real-time counts from filtered task list

### Priority Filter Skill
- **File**: `.claude/skills/priority-filter/priority-filter-skill.md`
- **Responsibility**: Filter tasks by priority level (Low/Medium/High/All)
- **Components**:
  - `PriorityFilter` - Dropdown or tabs component
  - State management: Updates task list query on selection

### Task Search Skill
- **File**: `.claude/skills/task-search/task-search-skill.md`
- **Responsibility**: Full-text search across task name and description
- **Components**:
  - `SearchInput` - Debounced search field (300ms delay)
  - Search logic: Client-side filter or API query parameter
- **UX**: Clear button, search icon, "No results" state

### Task Sort Skill
- **File**: `.claude/skills/task-sort/task-sort-skill.md`
- **Responsibility**: Sort tasks by creation date or priority
- **Components**:
  - `SortDropdown` - Options: Newest First, Oldest First, Priority High-Low, Priority Low-High
  - Sorting logic: Array sort or database ORDER BY

### Task List Skill
- **File**: `.claude/skills/task-list/task-list-skill.md`
- **Responsibility**: Responsive card-based list of tasks with integrated filters
- **Components**:
  - `TaskList` - Container managing filter/search/sort state
  - Pagination: 20 tasks per page, infinite scroll
  - Empty state component

### Task Card Skill
- **File**: `.claude/skills/task-card/task-card-skill.md`
- **Responsibility**: Premium dark task card displaying priority, status, and tags
- **Components**:
  - `TaskCard` - Card layout with checkbox, title, description, metadata, actions
  - Hover effects: Lift + violet glow
  - Truncation: Description max 2 lines with "...more"

### Task Edit Delete Skill
- **File**: `.claude/skills/task-edit-delete/task-edit-delete-skill.md`
- **Responsibility**: Inline edit and delete actions on task cards
- **Components**:
  - `EditButton` - Opens modal with pre-filled form
  - `DeleteButton` - Shows confirmation modal before deletion
  - Confirmation modal: "Delete this task? This cannot be undone."

### Completion Date Skill
- **File**: `.claude/skills/completion-date/completion-date-skill.md`
- **Responsibility**: Date picker shown conditionally when task marked completed
- **Components**:
  - `CompletionDatePicker` - Calendar widget or date input
  - Logic: Automatically set to current date on checkbox toggle, user can override

### Tag Management Skill
- **File**: `.claude/skills/tag-management/tag-management-skill.md`
- **Responsibility**: Tag input in add form and tag-based filtering
- **Components**:
  - `TagInput` - Type + Enter to add, click X to remove
  - `TagFilter` - Dropdown or autocomplete with existing tags
  - Tag chips: Violet background, rounded-full

### Empty State Skill
- **File**: `.claude/skills/empty-state/empty-state-skill.md`
- **Responsibility**: Beautiful message when no tasks match filters
- **Components**:
  - `EmptyState` - Illustration + message + CTA
  - Messages: "No tasks found. Create your first task!", "No matches. Try different filters."

### AI & Integration Skills

### OpenAI Agents Assistant Skill
- **File**: `.claude/skills/openai-agents-assistant/openai-agents-assistant-skill.md`
- **Responsibility**: Handles natural language task creation/update using OpenAI Agents SDK on backend
- **Functions**:
  - `parse_task_message(message: str, user_id: int) -> Task` - Extract structured task from NL
  - `infer_priority(text: str) -> str` - Detect urgency keywords → priority level
  - `extract_tags(text: str) -> list[str]` - Identify relevant tags from context
  - `generate_confirmation(task: Task) -> str` - Create friendly confirmation message
- **OpenAI Config**: Model `gpt-4o-mini`, system prompt for task extraction, function calling schema
- **Error Handling**: Graceful fallback for ambiguous input, ask clarifying questions

### AI Chat Integration Skill
- **File**: `.claude/skills/ai-chat-integration/ai-chat-integration-skill.md`
- **Responsibility**: Integrates AI assistant chat input into the dashboard UI
- **Components**:
  - `AIChatBubble` - Floating chat icon (bottom-right, pulsing violet glow)
  - `AIChatPanel` - Slide-in chat interface (300px wide)
  - `ChatMessage` - Individual message bubble (user vs assistant)
- **Interaction**: User types → Backend AI endpoint → Display response + created task

### Task Suggestion Skill
- **File**: `.claude/skills/task-suggestion/task-suggestion-skill.md`
- **Responsibility**: Generates AI-powered task recommendations based on user history
- **Functions**:
  - `analyze_patterns(user_id: int) -> dict` - Identify recurring tasks, common times
  - `suggest_tasks(patterns: dict) -> list[str]` - Generate suggestions
  - `render_suggestions(suggestions: list) -> Component` - UI for suggestion cards
- **Phase 3**: Not implemented yet, placeholder for future enhancement

### Performance & Quality Skills

### Performance Optimization Skill
- **File**: `.claude/skills/performance-optimization/performance-optimization-skill.md`
- **Responsibility**: Optimizes loading and responsiveness
- **Techniques**:
  - Code splitting: Dynamic imports for heavy components
  - Lazy loading: Images, modals, chat panel
  - Memoization: React.memo for TaskCard, useMemo for filtered lists
  - Debouncing: Search input, API calls
  - Skeleton loaders: Shimmer effect during data fetching
- **Monitoring**: Lighthouse scores, Core Web Vitals

### Accessibility Skill
- **File**: `.claude/skills/accessibility/accessibility-skill.md`
- **Responsibility**: Ensures high contrast and keyboard navigation in dark theme
- **Checks**:
  - Color contrast ratios (WCAG AA minimum: 4.5:1 text, 3:1 UI)
  - Keyboard focus indicators (violet ring-2)
  - ARIA labels for icon-only buttons
  - Semantic HTML (headings, landmarks, lists)
  - Screen reader testing (VoiceOver, NVDA)
- **Tools**: axe DevTools, Lighthouse accessibility audit

### Reviewer Security Skill
- **File**: `.claude/skills/reviewer-security/reviewer-security-skill.md`
- **Responsibility**: Validates code for JWT verification and user isolation
- **Checks**:
  - [ ] All API endpoints use `get_current_user()` dependency
  - [ ] Database queries filter by `user_id`
  - [ ] No SQL injection vulnerabilities (parameterized queries only)
  - [ ] Passwords never logged or returned in responses
  - [ ] JWT secret from environment (not hardcoded)
  - [ ] CORS configured correctly (whitelist origins)
  - [ ] Rate limiting enabled on auth endpoints

### Frontend Dev Subagent
- **File**: `.claude/subagents/frontend-dev-subagent.md`
- **Specialization**: Next.js App Router, TypeScript, TailwindCSS, React patterns
- **Responsibilities**:
  - Build responsive page components (`app/tasks/page.tsx`)
  - Implement client-side state management (React hooks, Context API)
  - Create reusable UI components (TaskCard, TaskList, AuthForm)
  - Handle API client logic with JWT injection
  - Implement error boundaries and loading states
- **Quality Checklist**:
  - [ ] Mobile-first responsive design (320px+)
  - [ ] Accessibility: ARIA labels, keyboard navigation, semantic HTML
  - [ ] Error handling: Toast notifications, fallback UI
  - [ ] Performance: Code splitting, lazy loading, memoization
- **Output**: TypeScript files, component tests, Storybook stories (if requested)

### Backend Dev Subagent
- **File**: `.claude/subagents/backend-dev-subagent.md`
- **Specialization**: FastAPI, SQLModel, Pydantic, RESTful API design
- **Responsibilities**:
  - Implement API endpoints following REST conventions
  - Define Pydantic request/response schemas
  - Write database queries with user_id filtering
  - Configure CORS, rate limiting, OpenAPI docs
  - Implement dependency injection (get_current_user, get_session)
- **Quality Checklist**:
  - [ ] All endpoints have OpenAPI doc strings
  - [ ] Pydantic models validate all inputs
  - [ ] Database queries filter by user_id
  - [ ] HTTP status codes follow REST standards (200, 201, 400, 401, 403, 404, 500)
  - [ ] Error responses include actionable messages
- **Output**: Python files, API tests, OpenAPI schema

### Reviewer Subagent (Phase 2 Enhancements)
- **File**: `.claude/subagents/reviewer-subagent.md` (v2.0)
- **New Phase 2 Checks**:
  - **Security Review**:
    - [ ] All API endpoints use `get_current_user()` dependency
    - [ ] Database queries filter by `user_id`
    - [ ] No SQL injection vulnerabilities (ORM used correctly)
    - [ ] Passwords never logged or returned in responses
    - [ ] JWT secret loaded from environment (not hardcoded)
  - **Architecture Compliance**:
    - [ ] All Phase 1 skills referenced and evolved (task-crud, cli-parser, error-validation, display-formatter)
    - [ ] All Phase 2 skills referenced (auth, database)
    - [ ] Subagents delegated to appropriately (frontend-dev, backend-dev)
  - **Code Quality**:
    - [ ] TypeScript strict mode enabled (frontend)
    - [ ] Python type hints complete (backend)
    - [ ] No `any` types in TypeScript
    - [ ] No bare `except:` in Python
- **Constitution Principle Validation**: Ensures Principles I-VIII enforced

## Scope

### In Scope (Phase I - Console Todo App)

**Basic Features** (Minimum Viable Product):
1. **Add Task**: Title (required) + Description (optional)
2. **Delete Task**: By ID
3. **Update Task**: Modify title and/or description by ID
4. **View Tasks**: List all with status indicators `[X]` completed, `[ ]` pending
5. **Mark Complete**: Toggle completion status by ID
6. **Quit**: Graceful exit

**Technical Constraints**:
- **Storage**: In-memory (Python list of dictionaries), no persistence
- **Interface**: Console/terminal only (stdin/stdout)
- **Data Structure**: `[{'id': int, 'title': str, 'description': str, 'completed': bool}]`
- **Dependency Management**: UV (fast Python package installer/resolver)

### Out of Scope (Deferred to Phase II+)

**Explicitly Excluded** (design must support future addition):
- Persistent storage (database, file system)
- Web interface or REST API
- User authentication/multi-user support
- Task categories, tags, priorities, due dates
- Search or filtering beyond view all
- Undo/redo functionality
- Cloud deployment or CI/CD pipelines

**Rationale**: Maintain focus on core functionality and architectural patterns. Modular design with skills ensures Phase II features integrate cleanly without rewrites.

### Technology Stack (Phase I)

- **Language**: Python 3.13+
- **Package Manager**: UV (replaces pip/poetry for speed)
- **Development Tool**: Claude Code with Spec-Kit Plus
- **Specification Framework**: Spec-Driven Development (SDD-RI)
- **Platform**: Cross-platform (Linux/macOS/WSL 2 on Windows)
- **Version Control**: Git with feature branches (`###-feature-name`)

**WSL 2 Note**: Windows users must use Windows Subsystem for Linux 2 for UV and Python environment consistency.

---

## Phase 2: ObsidianList Full-Stack Web Application Additions

### Purpose

Transform the Phase 1 console Todo into **ObsidianList** – a premium, dark-mode, multi-user full-stack web application with persistent storage, secure authentication, a marketing landing page, an advanced task dashboard with priority/tags/dates/stats/filters, and an AI Task Assistant powered by OpenAI Agents SDK. The app must feel luxurious, cyberpunk-inspired, and productivity-focused with a soothing yet powerful dark aesthetic.

**Core Transformation**:
- **From**: Single-user, in-memory, CLI-only
- **To**: Multi-user, database-backed, responsive web UI with AI assistant
- **Branding**: ObsidianList - "Your Second Brain in the Dark"
- **Enhanced Features**: Priority levels, tags, completion dates, real-time stats, smart filters, AI-powered task parsing

### App Branding

**Name**: ObsidianList

**Tagline**: "Your Second Brain in the Dark"

**Brand Identity**:
- Display name prominently in header and hero with violet gradient text
- Logo concept: Obsidian crystal shape with neon violet glow edges
- Voice: Calm, focused, empowering, minimalist
- Target audience: Knowledge workers, productivity enthusiasts, night-mode lovers

### Mandatory Dark Cyberpunk Aesthetic Theme

All UI components **MUST** follow this exact design system to maintain premium, cohesive visual identity.

**Color Palette** (use these exact hex codes):
- **Primary Background**: `#000000` (pure OLED black for main canvas)
- **Secondary Background**: `#0F0F0F` (cards, modals)
- **Tertiary Background**: `#1A1A1A` (hover states, subtle elevation)
- **Borders**: `#262626` (dividers, card outlines)
- **Text - Body**: `#E0E0E0` (primary readable text)
- **Text - Headings**: `#FFFFFF` (page titles, emphasis)
- **Primary Accent**: `#8B5CF6` (violet - buttons, links, active states)
- **Hover/Active Accent**: `#A78BFA` (lighter violet for interactions)
- **Muted/Disabled**: `#4B5563` (inactive elements, placeholder text)
- **NO Green or Red**: Use violet shades only (`#9333EA` for success, `#C084FC` for warnings)

**Typography**:
- **Font Family**: Inter or Geist (modern, clean sans-serif)
- **Headings**: Font weight 700, letter spacing -0.02em
- **Body**: Font weight 400, line height 1.6
- **Code/Monospace**: JetBrains Mono (for task IDs, timestamps)

**Effects & Interactions**:
- **Glow Shadows**: `box-shadow: 0 0 20px rgba(139, 92, 246, 0.2)` on hover
- **Transitions**: `transition: all 300ms cubic-bezier(0.4, 0, 0.2, 1)` for smooth interactions
- **Border Radius**: `border-radius: 0.5rem` (8px) for cards, `1rem` (16px) for modals
- **Hover Lifts**: `transform: translateY(-2px)` with increased shadow on cards
- **Focus States**: `ring-2 ring-violet-500 ring-offset-2 ring-offset-black` for accessibility

**Component Guidelines**:
- **Buttons**: Violet fill for primary, violet outline for secondary, ghost for tertiary
- **Inputs**: Black background, violet border on focus, white text
- **Cards**: `#0F0F0F` background, `#262626` border, subtle violet glow on hover
- **Badges** (priority, tags): Violet text on dark violet/20 background, rounded-full
- **Checkboxes**: Custom styled with violet check on completion

**Tailwind-First Requirement**:
- Use Tailwind utility classes for 95%+ of styling
- Custom CSS only for complex animations or gradients
- Example gradient text: `bg-gradient-to-r from-violet-400 to-fuchsia-500 bg-clip-text text-transparent`

**Responsive Breakpoints**:
- Mobile: `320px+` (stack cards vertically)
- Tablet: `768px+` (2-column layout)
- Desktop: `1024px+` (sidebar + main content)
- Wide: `1536px+` (max-width container with centered content)

### Public Landing Page Requirements

**Layout Order** (top to bottom):

1. **Hero Section**:
   - Full viewport height (`min-h-screen`)
   - Background: Pure black (`#000000`) with cyberpunk dark image (neon violet tones, abstract tech patterns)
   - Centered content:
     - "ObsidianList" in large gradient violet text (`text-6xl md:text-8xl font-bold`)
     - Tagline "Your Second Brain in the Dark" (`text-xl md:text-2xl text-gray-400`)
     - Primary CTA button: "Get Started Free" (violet, large, with glow effect)
     - Optional: Animated violet particles/lines in background (subtle)

2. **How It Works Section**:
   - 4 dark feature cards in grid layout (`grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4`)
   - Each card:
     - `#0F0F0F` background, `#262626` border
     - Icon (violet, 48px)
     - Heading (white, bold)
     - Description (gray-400, 2-3 sentences)
   - Features to highlight:
     1. **AI Natural Language**: "Just type what you need. AI understands context."
     2. **Advanced Organization**: "Priority levels, tags, dates, and custom filters."
     3. **Real-Time Stats**: "Track pending, completed, and high-priority tasks at a glance."
     4. **Secure Multi-User**: "Your tasks, your account, encrypted and isolated."

3. **Call to Action Section**:
   - Centered container on black background
   - Large heading: "Ready to Organize in the Shadows?" (`text-5xl font-bold`)
   - Subtitle: "Join thousands who've made the switch to ObsidianList."
   - Big violet signup button with arrow icon
   - Optional: Social proof (user count, task count, satisfaction rating)

4. **Specs Image Section**:
   - Large dashboard mockup/screenshot (desktop + mobile views)
   - Bullet feature highlights on side:
     - ✓ Dark mode perfected
     - ✓ Lightning-fast search
     - ✓ Keyboard shortcuts
     - ✓ Mobile optimized
     - ✓ AI task assistant
   - Background: Subtle violet gradient fade

5. **Footer**:
   - Black background (`#000000`)
   - Logo + "ObsidianList" branding (left)
   - Navigation links (center): Features, Pricing, Docs, Support
   - Social icons (right): GitHub, Twitter, Discord (violet on hover)
   - Copyright notice: "© 2026 ObsidianList. Your Second Brain in the Dark."

**Accessibility Requirements**:
- All images have alt text
- Headings follow semantic hierarchy (h1 → h2 → h3)
- Sufficient color contrast (WCAG AA minimum)
- Keyboard navigation for all interactive elements

### Technology Stack (Mandatory)

**Frontend**:
- **Framework**: Next.js 16+ using App Router
- **Language**: TypeScript
- **Styling**: TailwindCSS (responsive, mobile-first, dark theme configured)
- **Authentication**: Better Auth client SDK
- **API Client**: Fetch API with JWT token injection
- **AI Integration**: OpenAI client for chat interface (frontend displays responses)
- **CRITICAL**: NO direct database connection - all data operations via FastAPI backend API

**Backend**:
- **Framework**: FastAPI (Python)
- **ORM**: SQLModel (combines SQLAlchemy + Pydantic) - **ONLY USED IN BACKEND**
- **Database**: Neon Serverless PostgreSQL - **ONLY ACCESSED FROM BACKEND**
- **Authentication**: Better Auth with JWT plugin enabled
- **Validation**: Pydantic models for all request/response schemas
- **AI Engine**: OpenAI Agents SDK for natural language task parsing

**Shared Configuration**:
- **Environment Variables** (`.env` file):
  - `BETTER_AUTH_SECRET` - Shared secret for JWT signing/verification (frontend + backend)
  - `DATABASE_URL` - Neon PostgreSQL connection string (**BACKEND ONLY** - never exposed to frontend)
  - `BETTER_AUTH_URL` - Base URL for Better Auth endpoints
  - `OPENAI_API_KEY` - OpenAI API key for AI assistant (**BACKEND ONLY**)

**Deployment Architecture**:
- **Monorepo Structure**: `/frontend` (Next.js), `/backend` (FastAPI)
- **Development**: localhost:3000 (frontend), localhost:8000 (backend)
- **Production**: Vercel (frontend - REQUIRED), Railway/Render/local (backend)
- **Deliverables**: Vercel-deployed frontend URL + local backend running for demo

**CRITICAL ARCHITECTURAL RULE - Neon Database Access**:

**MUST NEVER** allow frontend (Next.js) to connect directly to Neon PostgreSQL database.

**Enforcement**:
1. `DATABASE_URL` environment variable **ONLY** in backend `.env` file
2. Frontend has **NO** SQLModel, SQLAlchemy, or database client packages
3. All database operations (CRUD, queries, migrations) **EXCLUSIVELY** in FastAPI backend
4. Frontend communicates **ONLY** through REST API endpoints (JWT protected)
5. Code reviews reject any database imports in `frontend/` directory

**Rationale**:
- **Security**: Database credentials never exposed to browser/client
- **Architecture**: Clean separation of concerns (frontend = UI, backend = data/business logic)
- **Scalability**: Backend can implement caching, connection pooling, query optimization without frontend changes
- **Best Practice**: Standard 3-tier architecture (presentation, application, data layers)

**Correct Data Flow**:
```
User Browser → Next.js Frontend → HTTP/REST API (JWT) → FastAPI Backend → SQLModel → Neon PostgreSQL
```

**Violations That MUST Be Rejected**:
- ❌ Importing SQLModel in Next.js components
- ❌ Using Neon connection string in frontend environment variables
- ❌ Server Components making direct database queries
- ❌ Sharing database session/connection objects with frontend code

### Authentication & Security Principles

**VII. Zero Trust Security Model**

**MUST** enforce authentication on every request with user-scoped data access only.

**Requirements**:
1. **User Registration**: Email + password (Better Auth handles hashing, salt)
2. **Login Flow**:
   - Better Auth issues JWT token on successful login
   - Token stored in httpOnly cookies (XSS protection)
   - Token includes `user_id` claim
3. **API Authorization**:
   - Every API request **MUST** include `Authorization: Bearer <token>` header
   - FastAPI dependency `get_current_user()` verifies JWT signature and extracts `user_id`
   - Dependency injected into all protected endpoints
4. **Data Isolation**:
   - Every database query **MUST** filter by `user_id` (e.g., `WHERE user_id = :current_user_id`)
   - No cross-user data access permitted
   - Tasks belong to exactly one user (foreign key constraint)

**Error Handling**:
- Invalid/expired token → `401 Unauthorized`
- Valid token but accessing other user's task → `403 Forbidden`
- Missing token → `401 Unauthorized` with message "Authentication required"

**Rationale**: Prevents data leaks, ensures privacy, establishes security baseline for Phase 3 AI chatbot (which must also respect user boundaries).

**Enforcement**:
- Integration tests verify cross-user access blocked
- Code reviews check all endpoints use `get_current_user()` dependency
- Database schema enforces foreign key constraint `tasks.user_id → users.id`

### Persistence Principles

**VIII. Database-First Data Integrity**

**MUST** replace in-memory list with SQLModel models and enforce referential integrity.

**Schema Design**:

**Users Table**:
```python
class User(SQLModel, table=True):
    id: int = Field(primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    tasks: list["Task"] = Relationship(back_populates="owner")
```

**Tasks Table**:
```python
class Task(SQLModel, table=True):
    id: int = Field(primary_key=True)
    title: str = Field(max_length=200)
    description: str | None = Field(default=None)
    completed: bool = Field(default=False)
    priority: str = Field(default="low")  # "low", "medium", "high"
    completion_date: datetime | None = Field(default=None)  # Only set when marked completed
    tags: str | None = Field(default=None)  # JSON string: '["urgent", "work"]'
    user_id: int = Field(foreign_key="user.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    owner: User = Relationship(back_populates="tasks")
```

**Field Specifications**:
- `priority`: Must be one of `"low"`, `"medium"`, or `"high"` (validated in Pydantic schema)
- `completion_date`: Automatically set to current timestamp when task marked complete, nullable otherwise
- `tags`: JSON array stored as string (e.g., `'["urgent", "work", "personal"]'`), parsed on read

**Migration Strategy**:
- Use Alembic for schema versioning
- Initial migration creates `users` and `tasks` tables
- Foreign key constraint ensures orphaned tasks impossible
- Index on `user_id` for fast filtering

**CRUD Operations** (database-backed):
- **Create**: `session.add(task)` → `session.commit()`
- **Read**: `session.exec(select(Task).where(Task.user_id == user_id))`
- **Update**: Modify SQLModel instance → `session.commit()`
- **Delete**: `session.delete(task)` → `session.commit()`

**Rationale**: Persistent storage enables multi-device access, data durability, and prepares for Phase 3 analytics (task completion rates, user engagement).

**Enforcement**:
- All CRUD operations use SQLModel ORM (no raw SQL for basic operations)
- Database skill (`@scales/database-skill.md`) encapsulates session management
- Integration tests verify referential integrity constraints

### Advanced Dashboard Requirements

**Layout Structure**:

**Sidebar** (left, collapsible on mobile):
- User info section:
  - Username display (from authenticated user)
  - Logout button (slider animation)
- Navigation items (future-ready):
  - Dashboard (active)
  - Settings (grayed out/coming soon)
  - Help (link to docs)
- Mobile: Hamburger menu, slides in from left

**Main Area**:

1. **Add Task Button/Modal**:
   - Prominent floating action button (FAB) with "+" icon (violet, bottom-right)
   - Modal opens with form fields:
     - Title (required, text input, max 200 chars)
     - Description (optional, textarea, max 1000 chars)
     - Priority (dropdown: Low/Medium/High with violet badges)
     - Status (radio: Pending/Completed/Marketing - defaults to Pending)
     - Completion Date (date picker, only shown when status = Completed)
     - Tags (chip input: type tag + Enter, max 10 tags, violet chips)
   - Validation: Title required, priority must be valid, tags unique
   - Submit button: "Create Task" (violet, full width)

2. **Task Statistics Cards** (top row, 3 cards):
   - **Pending Tasks**: Count of `completed = false` (violet accent)
   - **Completed Tasks**: Count of `completed = true` (lighter violet)
   - **High Priority**: Count of `priority = "high"` regardless of status (bold violet)
   - Each card: `#0F0F0F` background, large number (48px), label below, violet icon

3. **Filters & Controls Bar**:
   - **Priority Filter**: Dropdown (All/Low/Medium/High)
   - **Status Filter**: Tabs (All/Pending/Completed/Marketing)
   - **Search**: Full-text input (searches title + description, debounced 300ms)
   - **Sort**: Dropdown (Newest First/Oldest First/Priority High-Low/Priority Low-High)
   - Layout: Horizontal on desktop, stacks on mobile

4. **Task List**:
   - Card-based layout (not table)
   - Each task card:
     - Left: Custom checkbox (violet when checked)
     - Main content:
       - Title (white, bold, 18px)
       - Description (gray-400, truncated to 2 lines with "...more")
       - Metadata row: Priority badge + Tags chips + Created date (small, muted)
       - Completion date (if completed, shows "Completed on: YYYY-MM-DD")
     - Right: Action buttons (inline, appear on hover)
       - Edit (pencil icon, opens modal with pre-filled form)
       - Delete (trash icon, confirmation modal: "Delete this task? This cannot be undone.")
   - Hover state: Lift effect (`translateY(-2px)`), subtle violet glow
   - Empty state: "No tasks found. Create your first task!" with illustration

5. **AI Task Assistant Chat** (optional toggle, bottom-right):
   - Minimizable chat bubble icon (violet, pulsing glow)
   - Opens chat panel (300px wide, slides from right)
   - Chat interface:
     - Messages area (scrollable, dark background)
     - Input: "Ask AI to create tasks..." (text input + send button)
     - Example prompts: "Create a task to review PRs", "Add urgent meeting prep"
   - AI responses create tasks directly, show confirmation: "✓ Created: Review PRs (High priority)"

**Interaction Flow**:
- Clicking checkbox → PATCH `/api/{user_id}/tasks/{task_id}/complete` → Updates UI immediately (optimistic) + sets completion_date
- Click Edit → Opens modal with current values → PUT `/api/{user_id}/tasks/{task_id}` → Refreshes list
- Click Delete → Confirmation modal → DELETE `/api/{user_id}/tasks/{task_id}` → Removes from UI
- Filter/Search/Sort → Client-side filtering first (instant), then fetch filtered results from API if dataset large

**Performance**:
- Pagination: Load 20 tasks at a time, infinite scroll
- Skeleton loaders during API calls (shimmer effect, violet accent)
- Optimistic UI updates for better perceived performance

### AI Task Assistant

**Purpose**: Allow users to create and manage tasks using natural language instead of manual form filling.

**Architecture**:

**Backend** (OpenAI Agents SDK):
- Endpoint: `POST /api/{user_id}/tasks/ai-parse`
- Input: `{"message": "Remind me to call mom tomorrow at 3pm"}`
- Processing:
  1. OpenAI agent parses message into structured task data
  2. Extracts: title, description, priority (inferred from keywords like "urgent"), tags, due date
  3. Validates extracted data (title required, priority valid)
  4. Creates task in database (same as manual creation)
- Output: `{"task": {...}, "confirmation": "Created: Call mom (Medium priority, due 2026-01-10)"}`

**OpenAI Agent Configuration**:
- Model: `gpt-4o` or `gpt-4o-mini` (faster, cheaper)
- System prompt:
  ```
  You are a task parsing assistant for ObsidianList. Extract structured task data from user messages.
  Output JSON: {"title": str, "description": str|null, "priority": "low"|"medium"|"high", "tags": list[str]}
  Infer priority from keywords: urgent/asap/critical → high, important/soon → medium, default → low.
  Extract tags from context (e.g., "work meeting" → ["work", "meeting"]).
  If message unclear, ask clarifying question.
  ```
- Function calling: Define `create_task` function schema for structured output

**Frontend Integration**:
- Chat interface in dashboard (collapsible panel)
- User types message → Send to backend AI endpoint → Display AI response → Show created task in list
- Loading state: "AI is thinking..." with animated dots
- Error handling: "Sorry, I couldn't understand that. Try: 'Add task to review code'"

**Example Interactions**:
- Input: "Urgent: Deploy new feature to production"
  - Output: Task created with title "Deploy new feature to production", priority "high", tag "urgent"
- Input: "Buy groceries milk eggs bread"
  - Output: Task "Buy groceries", description "milk, eggs, bread", priority "low", tags ["shopping"]
- Input: "Team meeting notes"
  - AI asks: "When is the meeting? Any specific agenda?"
  - User: "Tomorrow 2pm, discuss Q1 goals"
  - Output: Task "Team meeting notes", description "Tomorrow 2pm, discuss Q1 goals", tags ["meeting", "work"]

**Future Enhancements** (Phase 3):
- Task suggestions based on history: "You usually review PRs on Fridays. Want me to add it?"
- Recurring tasks: "Remind me every Monday" → Creates repeating task
- Smart prioritization: AI learns from user's completion patterns

### Reusable Intelligence (Mandatory for +200 Bonus)

**MUST** evolve all Phase 1 skills and introduce Phase 2-specific skills to maintain modularity.

**Phase 1 Skill Evolution**:

1. **Task CRUD Skill** (`@scales/task-crud-skill.md` → v2.0):
   - **Change**: Replace in-memory list with SQLModel `session.exec()` calls
   - **Interface Preservation**: Function signatures unchanged (`add_task(title, description, user_id)`)
   - **New Parameter**: `user_id: int` added to all functions for data isolation

2. **CLI Parser Skill** (`@scales/cli-parser-skill.md` → v2.0):
   - **Expansion**: Parse REST API path parameters (`/api/{user_id}/tasks/{task_id}`)
   - **New Format**: Returns Pydantic models (`CreateTaskRequest`, `UpdateTaskRequest`)

3. **Error Validation Skill** (`@scales/error-validation-skill.md` → v2.0):
   - **Extension**: Validate JWT tokens, check user ownership before operations
   - **HTTP Errors**: Return FastAPI `HTTPException` with appropriate status codes

4. **Display Formatter Skill** (`@scales/display-formatter-skill.md` → v2.0):
   - **New Output**: Generate JSON responses (`{"tasks": [...]}`) for API
   - **Frontend Adapter**: Convert JSON to React components (task cards, lists)

**Phase 2 New Skills**:

5. **Auth Skill** (`@scales/auth-skill.md`):
   - **Responsibility**: JWT verification, user extraction, token refresh logic
   - **Functions**: `verify_token()`, `get_current_user()`, `create_access_token()`

6. **Database Skill** (`@scales/database-skill.md`):
   - **Responsibility**: SQLModel session management, connection pooling, migration helpers
   - **Functions**: `get_session()`, `init_db()`, `run_migrations()`

**Phase 2 Subagents**:

7. **Frontend Dev Subagent** (`@agents/frontend-dev-subagent.md`):
   - **Role**: Build Next.js pages, components, API route handlers
   - **Checklist**: Responsive design, accessibility (ARIA labels), error boundaries

8. **Backend Dev Subagent** (`@agents/backend-dev-subagent.md`):
   - **Role**: Implement FastAPI endpoints, Pydantic schemas, database queries
   - **Checklist**: OpenAPI docs, CORS config, rate limiting

9. **Reviewer Subagent** (`@agents/reviewer-subagent.md` → v2.0):
   - **New Checks**: Verify `user_id` filtering in all queries, check JWT dependency usage
   - **Security Review**: Ensure no SQL injection, validate input sanitization

**Rationale**: Skill evolution demonstrates architectural foresight. Reusing Phase 1 skills with adapted backends validates modular design and maximizes +200 bonus eligibility.

**Enforcement**:
- All Phase 2 specs **MUST** reference evolved Phase 1 skills + new Phase 2 skills
- Plan.md documents skill version changes and interface modifications
- Reviewer subagent validates skill usage before implementation approval

### Scope (Phase 2 Features)

**In Scope**:

**Public Landing Page** (marketing site):
- Hero section with ObsidianList branding and gradient text
- "How It Works" section (4 feature cards)
- Call-to-action section
- Specs image section with dashboard preview
- Footer with navigation and social links

**Enhanced Task Features** (5 basic + advanced):
1. **Add Task**: Modal form with title, description, **priority** (Low/Medium/High), **tags**, **completion date**
2. **Delete Task**: Delete button with confirmation modal ("This cannot be undone")
3. **Update Task**: Inline edit button opening pre-filled modal
4. **View Tasks**: Card-based layout with **priority badges**, **tag chips**, **completion dates**
5. **Mark Complete**: Custom checkbox (violet) that sets `completion_date` automatically

**Advanced Dashboard Features**:
- **Sidebar**: Username display + logout slider (collapsible on mobile)
- **Task Statistics**: 3 counter cards (Pending, Completed, High Priority)
- **Filters**: Priority dropdown (All/Low/Medium/High), Status tabs (All/Pending/Completed/Marketing)
- **Search**: Full-text search across title + description (debounced 300ms)
- **Sort**: Dropdown (Newest/Oldest/Priority High-Low/Priority Low-High)
- **Empty State**: Friendly message with illustration when no tasks

**AI Task Assistant**:
- Chat bubble icon (bottom-right, violet glow, minimizable)
- Chat panel (300px, slides from right)
- Natural language input: "Urgent: Deploy to production" → Creates high-priority task
- Backend: OpenAI Agents SDK endpoint `/api/{user_id}/tasks/ai-parse`
- Confirmation messages: "✓ Created: Deploy to production (High priority)"

**REST API Endpoints**:
```
Authentication:
POST   /auth/signup              → User registration (Better Auth)
POST   /auth/login               → Login, returns JWT in httpOnly cookie
POST   /auth/logout              → Clear session

Tasks (all require JWT):
GET    /api/{user_id}/tasks                    → List all tasks (filtered by user_id)
POST   /api/{user_id}/tasks                    → Create task (priority, tags, completion_date)
GET    /api/{user_id}/tasks/{task_id}          → Get single task
PUT    /api/{user_id}/tasks/{task_id}          → Update task (all fields editable)
DELETE /api/{user_id}/tasks/{task_id}          → Delete task
PATCH  /api/{user_id}/tasks/{task_id}/complete → Toggle completion (sets completion_date)

AI:
POST   /api/{user_id}/tasks/ai-parse           → Natural language task creation
```

**Authentication Pages**:
- `/` - Landing page (public, no auth required)
- `/signup` - User registration form (Better Auth integration)
- `/login` - Login form with "Remember me" option
- `/tasks` - Dashboard (protected, requires JWT)

**Design System Requirements**:
- **Dark Cyberpunk Theme**: Pure black (#000000) background, violet (#8B5CF6) accents
- **Tailwind-first styling**: 95%+ utility classes
- **Responsive**: Mobile (320px+), Tablet (768px+), Desktop (1024px+)
- **Accessibility**: WCAG AA contrast, keyboard navigation, ARIA labels
- **Interactions**: 300ms transitions, hover lifts, violet glow effects

**Deliverables**:
1. **Vercel-deployed frontend URL** (REQUIRED) - Live public landing page + dashboard
2. **Local backend running** - FastAPI server on localhost:8000 for demo
3. **Monorepo structure**: `/frontend` (Next.js), `/backend` (FastAPI)
4. **Database**: Neon PostgreSQL with User and Task tables (priority, tags, completion_date fields)
5. **Documentation**: README with setup instructions, environment variables, deployment guide

**Out of Scope** (deferred to future):
- Task due dates (only completion dates tracked)
- Collaborative features (task sharing, comments, team workspaces)
- Analytics dashboard (task completion rates, time tracking)
- Export/import (CSV, JSON)
- Email notifications
- Calendar integration

**Rationale**: Focus on core ObsidianList experience - beautiful dark UI, AI assistance, secure multi-user. Establishes premium brand identity and technical foundation for future enhancements.

**Enforcement**:
- API contract tests verify exact endpoint paths and JWT protection
- Frontend E2E tests validate responsive behavior + dark theme consistency
- Security tests confirm user isolation (no cross-user task access)
- Design review validates ObsidianList aesthetic (violet accents, pure black background)

## Development Workflow

All development follows the Spec-Driven Development workflow enforced by Spec-Kit Plus commands.

### Feature Development Lifecycle

1. **Specify** (`/sp.specify`): Create `specs/<feature>/spec.md` with user stories, acceptance criteria, requirements
2. **Plan** (`/sp.plan`): Generate `specs/<feature>/plan.md` with architecture, technical decisions, project structure
3. **Task Breakdown** (`/sp.tasks`): Produce `specs/<feature>/tasks.md` with dependency-ordered, testable tasks
4. **Implement** (`/sp.implement`): Execute tasks, referencing skills and running tests (if specified)
5. **Review** (Reviewer subagent): Verify constitution compliance, skill usage, code quality
6. **Document** (`/sp.adr`): Record architectural decisions if significance criteria met
7. **Record** (`/sp.phr`): Create Prompt History Record for learning and traceability

### Branching Strategy

- **Main Branch**: `main` - Production-ready code only
- **Feature Branches**: `###-feature-name` - Numbered (e.g., `001-add-task`, `002-view-tasks`)
- **Commits**: Small, atomic, referencing task IDs (`T001: Initialize project structure`)

### Constitution Check Gates

Every feature plan (`plan.md`) **MUST** pass Constitution Check before implementation:

**Pre-Research Gate** (before Phase 0):
- [ ] Feature references applicable skills (task-crud, cli-parser, error-validation, display-formatter)
- [ ] User stories are independently testable
- [ ] Requirements specify error handling expectations

**Pre-Implementation Gate** (after Phase 1 design):
- [ ] Code structure follows PEP 8 and type hints specified
- [ ] Error validation skill integrated for all inputs
- [ ] No manual coding planned (all via spec refinement)
- [ ] Modular classes designed (e.g., TodoManager, CLIParser)

**Failure Handling**: If gates fail, refine spec.md and regenerate plan.md. Do not proceed to implementation.

## Governance

### Amendment Procedure

1. **Proposal**: Identify constitutional conflict or missing principle
2. **Documentation**: Create ADR documenting need, options, tradeoffs
3. **Approval**: User (project owner) must explicitly consent
4. **Migration**: Update constitution, propagate to templates (plan, spec, tasks)
5. **Version Bump**: Increment `CONSTITUTION_VERSION` per semantic versioning
   - **MAJOR**: Principle removal or redefinition (breaking change)
   - **MINOR**: New principle added or material expansion
   - **PATCH**: Clarifications, wording fixes, typo corrections

### Versioning Policy

- **Version Format**: MAJOR.MINOR.PATCH (e.g., 1.0.0, 1.1.0, 1.1.1)
- **Ratification Date**: Date of initial approval (below)
- **Last Amended Date**: Date of most recent approved change
- **Template Sync**: All amendments trigger template consistency checks

### Compliance Review

**Every Specification** must begin with:
```
Adhering to Constitution Principles:
- Spec-Driven Development Only (Principle I)
- Clean Code Standards (Principle II)
- Reusable Intelligence (Principle III)
- [... list applicable principles]
```

**Reviewer Subagent** (`@agents/reviewer.md`) checks for:
- Ignored skills (e.g., manual CRUD instead of task-crud-skill)
- PEP 8 violations or missing type hints
- Unhandled errors or missing validation
- Constitution principle deviations

**Enforcement Escalation**:
1. Automated checks (linting, type checking) fail CI/CD
2. Reviewer subagent flags violations in code review
3. Non-compliant specs rejected before implementation
4. Repeated violations trigger constitution amendment discussion

### Architectural Decision Records (ADRs)

**When to Create**: Decisions meeting **all three criteria**:
1. **Impact**: Long-term consequences (framework choice, data model, security approach)
2. **Alternatives**: Multiple viable options considered
3. **Scope**: Cross-cutting, influences system design

**Suggestion Format** (never auto-create):
```
📋 Architectural decision detected: [Brief description]
   Document reasoning and tradeoffs? Run `/sp.adr [decision-title]`
```

**Examples Requiring ADRs**:
- Choosing in-memory list vs. SQLite for Phase I storage
- CLI parser design (regex vs. split-based vs. library like `argparse`)
- Error handling strategy (exceptions vs. result types)

**Storage**: `history/adr/###-decision-title.md`

### Prompt History Records (PHRs)

**Mandatory Creation**: After every user prompt/command execution

**Routing** (all under `history/prompts/`):
- Constitution updates → `history/prompts/constitution/`
- Feature-specific → `history/prompts/<feature-name>/`
- General queries → `history/prompts/general/`

**Contents**: Full verbatim user input (no truncation), key assistant output, metadata (stage, date, model, files changed, tests run)

**Purpose**: Learning, traceability, debugging spec iterations

### Bonus Integration Strategy

**Reusable Intelligence Bonus** (+200 points):
- Use all four skills (task-crud, cli-parser, error-validation, display-formatter) from start
- Reference skills explicitly in every spec.md Requirements section
- Document skill interactions in plan.md Architecture section

**Urdu Support Bonus** (+100 points - Phase II):
- Design string literals in constants/config for easy translation
- CLI parser supports Urdu command aliases (`view` → `دیکھیں`)
- Display formatter handles RTL (right-to-left) text rendering

**Voice Interface Bonus** (Phase III):
- Display formatter generates speech-friendly text (e.g., "Task 1: Buy milk. Status: Not completed.")
- CLI parser extends to natural language ("remind me to call mom")

### Success Metrics

**Constitution Adherence**:
- ✅ 100% of code generated via spec-driven development (no manual edits)
- ✅ 0 unhandled exceptions in production usage
- ✅ All 4 reusable skills referenced in feature specs
- ✅ PEP 8 compliance: 100% (verified by Black + mypy)

**User Experience**:
- ✅ 90%+ users complete add/view/complete tasks on first attempt (acceptance testing)
- ✅ Error messages provide actionable guidance (manual review)

**Documentation**:
- ✅ PHR created for every user interaction
- ✅ ADRs capture all significant decisions (3-criteria test)

---

**Version**: 1.2.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2026-01-09

**Guidance File**: `.claude/CLAUDE.md` for runtime development instructions with Claude Code.

**Amendment Notes**:
- v1.2.0 (2026-01-09): Added ObsidianList branding ("Your Second Brain in the Dark"), comprehensive dark cyberpunk aesthetic design system (pure black #000000, violet #8B5CF6 accents, exact color specs), public landing page requirements (hero, how-it-works, CTA, specs, footer sections), advanced dashboard features (stats cards, priority/status filters, full-text search, sort, inline edit/delete), expanded Task schema (priority, completion_date, tags fields), AI Task Assistant powered by OpenAI Agents SDK, 25+ new Phase 2 skills (landing-hero, obsidian-theme, task-stats, ai-chat-integration, etc.), Vercel deployment requirement, complete monorepo deliverables specification. **CRITICAL ADDITION**: Explicit architectural rule that frontend (Next.js) MUST NEVER connect directly to Neon PostgreSQL - all database operations EXCLUSIVELY through FastAPI backend API (JWT protected). DATABASE_URL environment variable BACKEND ONLY. Code reviews MUST reject database imports in frontend/. All Phase 1 content and Principles I-VIII preserved unchanged.
- v1.1.0 (2026-01-01): Added Phase 2 Full-Stack Web Application requirements. New Principles VII (Zero Trust Security) and VIII (Database-First Data Integrity). Expanded technology stack with Next.js, FastAPI, SQLModel, Neon PostgreSQL, Better Auth. Added Phase 2 reusable intelligence assets (auth-skill, database-skill, frontend-dev-subagent, backend-dev-subagent). All Phase 1 principles and content preserved unchanged.
