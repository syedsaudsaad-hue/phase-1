# Research Summary: Todo App Phase III Advanced Features

## Decision: Extend Task entity with due date, recurrence, and reminder fields
**Rationale**: To implement the Phase III advanced features while maintaining backward compatibility, we need to extend the existing Task entity with new properties for due dates, recurrence rules, and reminders. This approach maintains the clean architecture principles and allows for easy extension of functionality.

**Alternatives considered**:
- Separate entities for advanced tasks: Would complicate the architecture and make backward compatibility harder
- Separate storage for advanced features: Would violate the in-memory storage only requirement and complicate data management

## Decision: Use ISO 8601 format for date/time storage
**Rationale**: Using ISO 8601 format (YYYY-MM-DDTHH:MM:SS) for due dates and reminder times provides a standard, unambiguous format that's easily comparable and sortable. This format is widely recognized and supported by Python's standard library.

**Alternatives considered**:
- Unix timestamps: Less human-readable and harder to debug
- Custom string formats: Would require custom parsing and validation
- Date objects: Would complicate serialization if needed in the future

## Decision: Implement deterministic recurrence algorithm without background processes
**Rationale**: To comply with the constitution requirement of no background daemons or schedulers, we'll implement a deterministic recurrence algorithm that evaluates recurrence rules when the application is run. This approach ensures that recurring tasks are generated predictably based on the current time when the app is executed.

**Alternatives considered**:
- Background scheduler: Would violate the constitution's no-daemon requirement
- Cron-like system: Would require external scheduling and complicate the single-command execution requirement

## Decision: Implement CLI-based reminder checking
**Rationale**: To provide reminder functionality without external notification services or background processes, we'll implement a CLI command that users can run to check for upcoming reminders. This could be combined with system-level scheduling (like cron or Windows Task Scheduler) if desired, but the core functionality remains within the CLI.

**Alternatives considered**:
- Email notifications: Would require external services, violating the constitution
- Push notifications: Would require external services and background processes
- Sound alerts: Would require GUI components, moving away from CLI-only approach

## Decision: Use standard cron-like recurrence patterns
**Rationale**: Using familiar cron-like patterns (daily, weekly, monthly, yearly) with additional options for specific intervals will provide users with a recognizable and intuitive way to define recurring tasks. This approach balances simplicity with functionality.

**Alternatives considered**:
- Natural language parsing: Would add complexity and potential for errors
- Complex recurrence rules: Would be difficult to implement deterministically without background processes
- Fixed interval patterns only: Would be too limiting for user needs