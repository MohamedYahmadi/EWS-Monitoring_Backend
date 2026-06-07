# Early Warning System - Governance & Risk Register

As mandated by Section 16 of the syllabus, this risk register documents the potential risks associated with the Early Warning System and the corresponding technical and procedural controls.

## 1. Data Risks

### Risk D1: Accidental Leakage of Sensitive Student Data
* **Description**: Unauthorized actors or public access to student identities, attendance records, or counselor notes.
* **Severity**: High
* **Technical Control**: Simulated Role-Based Access Control (RBAC) via custom request headers. Strict separation of views. Database utilizes primary key relationships restricting visibility.
* **Procedural Control**: Strictly synthetic data is used for local runs and grading presentations. Real student records must never be uploaded.

### Risk D2: Data Ingestion Quality and Malformed Schema Errors
* **Description**: Operators upload empty columns, text values in integer slots, or out-of-bounds metrics, crashing the automated assessment pipeline.
* **Severity**: Medium
* **Technical Control**: Robust input schema check in the `/api/intake/upload/` endpoint. Explicit type-casting within a try-except block that returns a clean `HTTP 400 Bad Request` instead of crashing.
* **Procedural Control**: Clear template structure provided in the README for file formatting.

---

## 2. Decision Risks

### Risk DEC1: False Alarms / Over-Interpretation of Risk Scores
* **Description**: A student is incorrectly flagged as high risk due to exceptional circumstances (e.g. excused illness), causing undue stress or parental alerts.
* **Severity**: Medium
* **Technical Control**: Hard constraint of **Human-in-the-Loop Governance**. The system never automates alerts directly to parents/students.
* **Procedural Control**: A supervisor must review the record, write a justification, and manually select the action. Opaque "black-box" automation is blocked.

### Risk DEC2: Missed-Risk Cases (False Negatives)
* **Description**: A student experiencing severe disengagement is missed because their metrics fall just outside the hardcoded boundary settings.
* **Severity**: High
* **Technical Control**: Dynamic Policy Threshold configuration screen, allowing admins to calibrate settings based on school context.

---

## 3. Operational Risks

### Risk OP1: Unauthorized Intervention Manipulation
* **Description**: A user with lower privilege (`OPERATOR` or external actor) attempts to write, create, or update intervention plans.
* **Severity**: High
* **Technical Control**: Role check interceptor on `/api/interventions/` views. If a role other than `SUPERVISOR` or `ADMIN` is detected, request is aborted and a security warning is logged.
* **Procedural Control**: Periodic audits of system logs to inspect blocked access attempts.

### Risk OP2: Silent Workflow Failures Without Alerts
* **Description**: A case gets stuck in the state machine pipeline or is closed without completion evidence, causing the student to be forgotten.
* **Severity**: High
* **Technical Control**: Logging and telemetry capturing every state change. Case list filters display outstanding items sorted by last update.
* **Procedural Control**: Weekly supervisor triage meetings to review cases that have been in the `NEW` or `IN_REVIEW` states for more than 7 days.
