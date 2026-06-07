# Early Warning System - Data Dictionary & Schema Documentation

This data dictionary outlines the models, fields, database types, and constraints defined in the EWS Core Domain Layer.

---

## 1. `Student` Table
Stores synthetic student identifiers.

| Field Name | Type | Key | Nullable | Description / Validation Rules |
| :--- | :--- | :---: | :---: | :--- |
| `student_id` | `VARCHAR(50)` | Primary | No | Unique business key, e.g., `STD_01`, `STD_02`. |
| `full_name` | `VARCHAR(100)` | - | No | Full name (synthetic, e.g., "Student A"). |
| `academic_level` | `VARCHAR(50)` | - | No | School year, e.g., "3ème Année". |

---

## 2. `CaseRecord` Table
Stores raw weekly metrics and calculated risk classifications.

| Field Name | Type | Key | Nullable | Description / Validation Rules |
| :--- | :--- | :---: | :---: | :--- |
| `id` | `INTEGER` | Primary | No | Auto-incrementing identifier. |
| `student_id` | `VARCHAR(50)` | Foreign | No | Link to `Student` primary key. |
| `absences_count` | `INTEGER` | - | No | Total counted absences. Default: `0`. Must be `>= 0`. |
| `grade_trend` | `FLOAT` | - | No | Grade delta trend. E.g., `-3.5` represents declining marks. |
| `risk_status` | `VARCHAR(10)` | - | No | Computed classification. Choices: `LOW`, `MEDIUM`, `HIGH`. |
| `updated_at` | `DATETIME` | - | No | Timestamp of the last ingestion sync. |

### Automatic Risk Calculations
The table status gets updated during model `save()` operations using dynamic values from `SystemPolicy`:
* **`HIGH`**: If absences exceed the `high_absences_threshold`.
* **`MEDIUM`**: If absences exceed the `medium_absences_threshold` OR grade trend falls below the `medium_grade_trend_threshold`.
* **`LOW`**: Otherwise.

---

## 3. `InterventionPlan` Table
Tracks decisions, state transitions, and audit records logged by Supervisors.

| Field Name | Type | Key | Nullable | Description / Validation Rules |
| :--- | :--- | :---: | :---: | :--- |
| `id` | `INTEGER` | Primary | No | Auto-incrementing identifier. |
| `case_record_id` | `INTEGER` | Foreign | No | Link to `CaseRecord` identifier. |
| `action_planned` | `VARCHAR(255)` | - | No | Short description of remediation action. |
| `explanation` | `TEXT` | - | No | Rationale. Minimum 5 words required for verification. |
| `workflow_state` | `VARCHAR(20)` | - | No | Choices: `NEW`, `IN_REVIEW`, `INTERVENTION`, `FOLLOW_UP`, `CLOSED`. |
| `created_at` | `DATETIME` | - | No | Timestamp of creation. |
| `updated_by` | `VARCHAR(100)` | - | No | Identity of supervisor who logged the choice. |

---

## 4. `SystemPolicy` Table (New)
Stores dynamic threshold parameters manageable by the Admin role.

| Field Name | Type | Key | Nullable | Description / Default Value |
| :--- | :--- | :---: | :---: | :--- |
| `id` | `INTEGER` | Primary | No | Auto-incrementing identifier. Single row configuration. |
| `high_absences_threshold` | `INTEGER` | - | No | Threshold for HIGH risk level. Default: `5`. |
| `medium_absences_threshold` | `INTEGER` | - | No | Threshold for MEDIUM risk level. Default: `3`. |
| `medium_grade_trend_threshold` | `FLOAT` | - | No | Grade trend threshold for MEDIUM risk level. Default: `-2.0`. |
