---
id: "1"
title: "Update Project Constitution"
stage: "constitution"
date_iso: "2026-01-11"
surface: "agent"
model: "default"
feature: "none"
branch: "main"
user: "user"
command: "/sp.constitution # CONSTITUTION.md"
labels: ["constitution", "setup", "governance"]
spec: null
ticket: null
adr: null
pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
links: []
outcome: "Successfully updated the project constitution with specific principles, technology stack, project structure, code standards, development workflow, quality gates, non-negotiables, and evaluation criteria."
evaluation: "The constitution update was completed successfully with all required elements included. The new constitution provides clear governance for the Todo Evolution System project."
---

# Prompt History Record

## Summary
Updated the project constitution for the Todo Evolution System with comprehensive governance principles and development guidelines.

## Prompt Text
```
---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
handoffs: 
  - label: Build Specification
    agent: sp.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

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


/sp.constitution # CONSTITUTION.md

Project: Todo Evolution System

## Core Principles
- **Spec-Driven**: No code without spec first
- **AI-First**: Claude Code writes all code (zero manual coding)
- **Clean Code**: PEP 8, type hints, 80% test coverage
- **Phase Isolation**: Each phase is self-contained

## Technology Stack
- Python 3.13+ only
- UV package manager (no pip/poetry)
- Claude Code + Spec-Kit Plus
- Git/GitHub

## Project Structure
```
todo-evolution/
├── CONSTITUTION.md              # This file
├── README.md                    # Project overview
│
└── phase-1/                     # Phase I work (all isolated here)
    ├── README.md                # Phase setup & usage
    ├── CLAUDE.md                # AI instructions
    ├── specs/                   # Specifications
    ├── src/                     # Source code
    │   ├── models/
    │   ├── services/
    │   └── cli/
    ├── tests/                   # Test files
    ├── docs/                    # Prompts & iterations
    └── pyproject.toml           # UV config
```

## Code Standards
- PEP 8 compliant (linter enforced)
- Type hints on all functions
- Max 50 lines per function
- 80%+ test coverage mandatory
- Docstrings for public methods

## Development Workflow
1. Write spec in `phase-1/specs/`
2. Generate plan with Spec-Kit Plus
3. Implement via Claude Code
4. Document prompts in `phase-1/docs/`
5. Review against spec

## Quality Gates
- ✅ Linting passes (zero errors)
- ✅ All tests pass
- ✅ 80%+ coverage
- ✅ Documentation current

## Non-Negotiables
- ❌ No manual coding
- ❌ No code from Stack Overflow/tutorials
- ✅ Every phase in separate folder
- ✅ All code traces to specs
- ✅ Process documented

## Evaluation
- **Process (40%)**: Spec quality, prompts, iterations
- **Product (35%)**: Working code, tests, quality
- **Documentation (25%)**: Specs, README, CLAUDE.md

---
**Version**: 1.0  
**Active Phase**: Phase I  
**Date**: January 11, 2026
```

## Response Text
```
I'll help you create or update the project constitution based on the provided information. Let me start by checking if a constitution template already exists and then create the updated constitution file.

...

[Response content showing the steps taken to create/update the constitution]
```