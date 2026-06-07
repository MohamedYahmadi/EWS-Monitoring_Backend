# Early Warning System - Workflow State Machine

The case lifecycle progresses through a structured sequence of state transitions to prevent silent failures and ensure compliance with educational guidelines.

## State Transitions Diagram

```mermaid
stateDiagram-v2
    [*] --> NEW : Operator Ingestion (Risk level exceeds threshold)
    NEW --> IN_REVIEW : Supervisor opens case for diagnostic evaluation
    IN_REVIEW --> INTERVENTION : Supervisor commits remediation plan
    INTERVENTION --> FOLLOW_UP : Case moves to observation phase
    FOLLOW_UP --> CLOSED : Supervisor marks case resolved (successful outcome)
    FOLLOW_UP --> INTERVENTION : Relapse detected (requires additional action)
    IN_REVIEW --> CLOSED : False alarm / Case dismissed safely
```

## State Definitions

1. **`NEW` (New Flag)**: A student record has been ingested, and the automated classification system flagged them as `MEDIUM` or `HIGH` risk. No supervisor action has been taken yet.
2. **`IN_REVIEW` (In Diagnostic Evaluation)**: A supervisor has claimed the case and is examining the student's history, talking to teachers, or scheduling an initial chat.
3. **`INTERVENTION` (Structured Remediation Mobilized)**: A structured action plan (e.g. tutoring, parental meeting, psychological counseling) has been approved and is being executed.
4. **`FOLLOW_UP` (Follow Up Phase)**: The active remediation phase has ended, and the student's metrics are monitored for a trial period to check if performance stabilizes.
5. **`CLOSED` (Case Resolved / Dismissed)**: The student has successfully returned to `LOW` risk status, or the case was determined to be a false alarm. The case file is locked and archived.

## Transition Constraints & Security Rules
* **Blocked Transition**: An Operator cannot change the state of any case record.
* **Traceability**: Every state change triggers a database audit write recording the user role, timestamp, case reference ID, and previous/new states.
* **Governance Rule**: Transitioning to `INTERVENTION` requires a written explanation of at least 5 words detailing why the remediation is suitable.
