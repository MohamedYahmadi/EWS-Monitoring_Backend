# Early Warning System - Roles and Permissions Matrix

The project enforces role-based access control (RBAC) to ensure security and follow the division of duties required by the syllabus.

| Feature / Action | Operator Profile | Supervisor / Counselor | Admin / Manager |
| :--- | :---: | :---: | :---: |
| **Ingest Weekly Intake Data** | ✅ Yes | ❌ No | ❌ No |
| **View Active Risk Registry** | ❌ No | ✅ Yes | ✅ Yes |
| **Log Intervention Decisions** | ❌ No | ✅ Yes | ❌ No |
| **Close / Resolve Cases** | ❌ No | ✅ Yes | ❌ No |
| **Configure System Policies** | ❌ No | ❌ No | ✅ Yes |
| **View Overall System Analytics** | ❌ No | ✅ Yes | ✅ Yes |
| **Inspect System Audit Logs** | ❌ No | ❌ No | ✅ Yes |

## Role Descriptions & Responsibilities

### 1. Data Intake Operator (`OPERATOR`)
* **Primary Task**: Enters and updates records from weekly spreadsheets or file uploads.
* **Constraints**: Has no visibility into the active risk cases, parent contacts, or counselor recommendations to protect student privacy.

### 2. Academic Supervisor / Counselor (`SUPERVISOR`)
* **Primary Task**: Reviews flagged student profiles, reviews risk levels, decides on and documents intervention plans, and manages case lifecycle states.
* **Constraints**: Cannot perform bulk data ingestion or modify global system policies.

### 3. Admin / Manager (`ADMIN` / `MANAGER`)
* **Primary Task**: Configures global policies (such as high/medium risk thresholds) and monitors overall institutional outcomes.
* **Constraints**: Does not directly manage individual student files or log remediation actions to prevent data interference.
