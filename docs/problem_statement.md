# Early Warning System - Project Problem Statement

## 1. Population Under Study
The platform is designed to support **Tunisian secondary school students** (typically aged 14 to 19 years) in public educational institutions, with a focus on classes like *3ème Année* and *4ème Année* (Baccalauréat cycle), where academic pressure and dropout risks are statistically at their highest.

## 2. Problem Statement
Educational disengagement is a critical social challenge in Tunisia, leading to thousands of early school dropouts annually. The primary precursors to dropouts are:
* **Chronic Absenteeism**: Cumulative missed school days that disrupt learning continuity.
* **Declining Academic Trend**: A negative trajectory in exam marks and test scores over a term.

Without early detection mechanisms, school administrations only realize a student is in trouble after they fail their year or stop showing up entirely.

## 3. Decision Makers
The primary users of the system's output are **School Counselors**, **Academic Supervisors (Surveillants Généraux)**, and **School Principals**. They use the prioritized risk register to allocate guidance resources, schedule parent-teacher meetings, and organize academic remediation.

## 4. Operational Workflow
The system utilizes a structured, audit-logged workflow across three roles:
1. **Intake (Operator)**: Raw weekly attendance lists and grade fluctuations are ingested with format schema checks.
2. **Assessment (Decision Layer)**: The system automatically computes risk categories (`LOW`, `MEDIUM`, `HIGH`) based on active policies.
3. **Remediation (Supervisor)**: Flagged student cases are reviewed. The Supervisor selects a structured remediation path and writes a mandatory explanation justifying the intervention.
4. **Follow-up & Resolution**: The case is tracked through a transition pipeline (`NEW` ➔ `IN_REVIEW` ➔ `INTERVENTION` ➔ `CLOSED`).

## 5. Expected Value
* **Early Action**: Intervention happens within days of the first indicators rather than at the end of the semester.
* **Accountability**: Every action is trace-logged with the supervisor's identity and timestamp.
* **Transparency**: Human-in-the-loop validation ensures that automated scores are audited and justified.

## 6. Data and Ethics Boundary
* **Synthetic Data Only**: The project operates strictly on synthetic student profiles to protect student confidentiality.
* **Privacy Controls**: Sensitive attributes (such as behavioral notes and counselor comments) are restricted to authorized Supervisors and Admins.
* **No Black-Box Decisions**: Automated scoring only serves as a suggestion. An intervention cannot be launched without human review and written justification.
