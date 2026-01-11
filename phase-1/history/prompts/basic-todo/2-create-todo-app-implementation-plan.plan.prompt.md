---
id: "2"
title: "Create Todo App Implementation Plan"
stage: "plan"
date_iso: "2026-01-11"
surface: "agent"
model: "default"
feature: "basic-todo"
branch: "main"
user: "user"
command: "/sp.plan # /phase-1/.sp.plan ## Phase I: Todo Console App Implementation Plan **Requirements**: 5 features (Add, Delete, Update, View, Mark Complete) **Stack**: Python 3.13+, UV, Claude Code **Constitution**: Spec-driven, AI-first, 80% coverage, PEP 8 --- ## Stage 1: Setup (30 min) - Initialize UV project - Create structure: specs/, src/, tests/, docs/ - Setup pyproject.toml, git - **Done**: Working project structure --- ## Stage 2: Task Model (20 min) - Create `src/models/task.py` - Fields: id, title, description, status, created_at - Type hints + validation - **Done**: Task dataclass + tests **Prompt**: \"Create Task dataclass with id, title (1-100 chars), description (0-500 chars), status (bool), created_at. Type hints and tests.\" --- ## Stage 3: Todo Service (45 min) - Create `src/services/todo_service.py` - Methods: add_task, delete_task, update_task, get_all_tasks, mark_complete, mark_incomplete - In-memory dict storage - **Done**: All 5 features logic + 80% tests **Prompt**: \"Create TodoService with CRUD methods for 5 features. In-memory dict, auto-increment IDs, type hints, 80%+ test coverage.\" --- ## Stage 4: CLI Parser (30 min) - Create `src/cli/parser.py` - Commands: add, delete, update, list, complete, incomplete, help, exit - **Done**: Parser + validation + tests **Prompt**: \"Parse commands: add <title> <desc>, delete <id>, update <id> --title/--desc, list, complete <id>. Validation and tests.\" --- ## Stage 5: Command Handlers (45 min) - Create `src/cli/commands.py` - Connect to TodoService - Format: table with ✓/○ status - **Done**: Handlers + formatted output **Prompt**: \"Command handlers using TodoService. Table format: ID | Status | Title | Description. ✓=complete, ○=incomplete.\" --- ## Stage 6: Main App (20 min) - Create `src/main.py` - REPL loop - **Done**: Working CLI app **Prompt**: \"main.py with REPL: prompt (>) → parse → execute → display. Handle exit and Ctrl+C.\" --- ## Stage 7: Quality Gates (60 min) - Run: `pytest --cov=src tests/` - Run: `ruff check src/` - Run: `mypy src/` - Fix until all pass - **Done**: 80%+ coverage, zero lint errors --- ## Stage 8: Documentation (45 min) - Write README.md (setup + usage examples) - Write CLAUDE.md (AI context) - Document prompts in docs/prompts.md - Document iterations in docs/iterations.md - **Done**: All docs complete --- ## Stage 9: Submission (30 min) - Demo all 5 features - Verify checklist - Push to GitHub - **Done**: Ready for evaluation --- ## Checklist **Features**: - [ ] Add, Delete, Update, View, Mark Complete working **Constitution Compliance**: - [ ] 80%+ test coverage - [ ] PEP 8 (zero lint errors) - [ ] Type hints on all functions - [ ] Specs → Code traceability **Deliverables**: - [ ] CONSTITUTION.md (root) - [ ] phase-1/specs/ - [ ] phase-1/src/ - [ ] phase-1/tests/ - [ ] phase-1/README.md - [ ] phase-1/CLAUDE.md - [ ] phase-1/docs/prompts.md - [ ] phase-1/docs/iterations.md - [ ] GitHub pushed --- ## Flow ``` Setup → Model → Service → Parser → Handlers → Main → QA → Docs → Submit ``` --- **Version**: 1.0 **Date**: 2026-01-11 ``` --- ## 📁 Save As: ``` phase-1/.sp.plan"
labels: ["plan", "todo-app", "cli", "implementation"]
spec: null
ticket: null
adr: null
pr: null
files_yaml:
  - "phase-1/.sp.plan"
  - "phase-1/research.md"
  - "phase-1/data-model.md"
  - "phase-1/quickstart.md"
  - "phase-1/contracts/cli-contracts.md"
tests_yaml: []
links: []
outcome: "Successfully created a comprehensive implementation plan for the CLI todo app with research findings, data model, quickstart guide, and command contracts."
evaluation: "The implementation plan was completed successfully with all required components. It includes a detailed technical context, constitution check, project structure, research findings, data model, quickstart guide, and API contracts. The plan adheres to the project's constitution and is ready for the task breakdown phase."
---

# Prompt History Record

## Summary
Created a comprehensive implementation plan for the Phase I In-Memory Python Console Todo App, including research findings, data model, quickstart guide, and command contracts.

## Prompt Text
```
---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
handoffs:
  - label: Create Tasks
    agent: sp.tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: sp.checklist
    prompt: Create a checklist for the following domain...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/bash/setup-plan.sh --json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/bash/update-agent-context.sh qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.plan # /phase-1/.sp.plan

## Phase I: Todo Console App Implementation Plan

**Requirements**: 5 features (Add, Delete, Update, View, Mark Complete)
**Stack**: Python 3.13+, UV, Claude Code
**Constitution**: Spec-driven, AI-first, 80% coverage, PEP 8

---

## Stage 1: Setup (30 min)
- Initialize UV project
- Create structure: specs/, src/, tests/, docs/
- Setup pyproject.toml, git
- **Done**: Working project structure

---

## Stage 2: Task Model (20 min)
- Create `src/models/task.py`
- Fields: id, title, description, status, created_at
- Type hints + validation
- **Done**: Task dataclass + tests

**Prompt**: "Create Task dataclass with id, title (1-100 chars), description (0-500 chars), status (bool), created_at. Type hints and tests."

---

## Stage 3: Todo Service (45 min)
- Create `src/services/todo_service.py`
- Methods: add_task, delete_task, update_task, get_all_tasks, mark_complete, mark_incomplete
- In-memory dict storage
- **Done**: All 5 features logic + 80% tests

**Prompt**: "Create TodoService with CRUD methods for 5 features. In-memory dict, auto-increment IDs, type hints, 80%+ test coverage."

---

## Stage 4: CLI Parser (30 min)
- Create `src/cli/parser.py`
- Commands: add, delete, update, list, complete, incomplete, help, exit
- **Done**: Parser + validation + tests

**Prompt**: "Parse commands: add <title> <desc>, delete <id>, update <id> --title/--desc, list, complete <id>. Validation and tests."

---

## Stage 5: Command Handlers (45 min)
- Create `src/cli/commands.py`
- Connect to TodoService
- Format: table with ✓/○ status
- **Done**: Handlers + formatted output

**Prompt**: "Command handlers using TodoService. Table format: ID | Status | Title | Description. ✓=complete, ○=incomplete."

---

## Stage 6: Main App (20 min)
- Create `src/main.py`
- REPL loop
- **Done**: Working CLI app

**Prompt**: "main.py with REPL: prompt (>) → parse → execute → display. Handle exit and Ctrl+C."

---

## Stage 7: Quality Gates (60 min)
- Run: `pytest --cov=src tests/`
- Run: `ruff check src/`
- Run: `mypy src/`
- Fix until all pass
- **Done**: 80%+ coverage, zero lint errors

---

## Stage 8: Documentation (45 min)
- Write README.md (setup + usage examples)
- Write CLAUDE.md (AI context)
- Document prompts in docs/prompts.md
- Document iterations in docs/iterations.md
- **Done**: All docs complete

---

## Stage 9: Submission (30 min)
- Demo all 5 features
- Verify checklist
- Push to GitHub
- **Done**: Ready for evaluation

---

## Checklist

**Features**:
- [ ] Add, Delete, Update, View, Mark Complete working

**Constitution Compliance**:
- [ ] 80%+ test coverage
- [ ] PEP 8 (zero lint errors)
- [ ] Type hints on all functions
- [ ] Specs → Code traceability

**Deliverables**:
- [ ] CONSTITUTION.md (root)
- [ ] phase-1/specs/
- [ ] phase-1/src/
- [ ] phase-1/tests/
- [ ] phase-1/README.md
- [ ] phase-1/CLAUDE.md
- [ ] phase-1/docs/prompts.md
- [ ] phase-1/docs/iterations.md
- [ ] GitHub pushed

---

## Flow
```
Setup → Model → Service → Parser → Handlers → Main → QA → Docs → Submit
```

---

**Version**: 1.0
**Date**: 2026-01-11
```

---

## 📁 Save As:
```
phase-1/.sp.plan
```

## Response Text
```
I'll help create the implementation plan for your Todo Console App. Let me start by checking the directory structure and creating the necessary files.

...

[Response content showing the steps taken to create the implementation plan and related documents]
```