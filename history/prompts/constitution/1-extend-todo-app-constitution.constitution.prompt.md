---
id: 1
title: Extend Todo App Constitution
stage: constitution
date: 2025-01-01
surface: agent
model: gpt-4o
feature: todo-app
branch: main
user: user
command: /sp.constitution
labels: [constitution, todo-app, governance, advanced-features]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

```
/sp.constitution Extend the Todo App constitution for Advanced features.

Rules:
- No background daemons or schedulers
- Recurring logic must be deterministic
- Reminder system must be CLI-based
- No external notification services
- App must remain runnable via \`uv run main.py\`

All previous constraints still apply.
```

## Response snapshot

I have successfully extended the Todo App constitution to include advanced features while maintaining all previous constraints. The updates include:

1. Added a new Core Principle VII: Advanced Features Constraints that specifies:
   - No background daemons or schedulers allowed
   - Recurring logic must be deterministic and predictable
   - Reminder system must be CLI-based only
   - No external notification services
   - App must remain runnable via `uv run main.py` or equivalent single command

2. Added Advanced Features Requirements section to the Additional Constraints that reinforces:
   - No background daemons or schedulers
   - Deterministic recurring logic
   - CLI-based reminders only
   - No external notification services
   - Maintaining single-command execution
   - Preserving in-memory only constraint
   - Ensuring optional advanced features don't break existing functionality

3. Updated the version from 1.0.0 to 1.1.0 to reflect the addition of new guidance for advanced features

The constitution now provides clear guidance for implementing advanced features while maintaining the core principles of the application.

## Outcome

- ✅ Impact: Extended constitution for advanced features
- 🧪 Tests: No tests required for constitution update
- 📁 Files: 1 file updated (constitution.md)
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: Constitution maintains all previous constraints while adding advanced feature guidance

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement advanced features per new constitution