# Early Warning System (EWS) - Submission Package

This is the primary repository for the **Early Warning System (EWS)** project, built as an academic submission for the **Python Web Programming (Django)** course at SESAME University under the supervision of **Professor Chaouki Bayoudhi**.

This system identifies Tunisian secondary school students at risk of dropping out due to chronic absenteeism or grade decline, allowing operators to ingest metrics, supervisors to log intervention pathways, and administrators to configure global risk parameters.

---

## 1. Project Deliverables Directory

All required deliverables are indexed below:
* **Slides Outline**: Refer to Slide Blueprint section in [walkthrough.md](file:///C:/Users/Mohamed_Yahmadi/.gemini/antigravity/brain/32dfefdd-91ce-4bc2-b9b1-df3726c88a46/walkthrough.md).
* **Project Documentation**:
  * [docs/problem_statement.md](file:///c:/Users/Mohamed_Yahmadi/PycharmProjects/PythonProjectExam/docs/problem_statement.md) — Population, problem framing, and workflows.
  * [docs/roles_matrix.md](file:///c:/Users/Mohamed_Yahmadi/PycharmProjects/PythonProjectExam/docs/roles_matrix.md) — Security access and role matrix.
  * [docs/state_machine.md](file:///c:/Users/Mohamed_Yahmadi/PycharmProjects/PythonProjectExam/docs/state_machine.md) — Lifecycle progression rules.
  * [docs/risk_register.md](file:///c:/Users/Mohamed_Yahmadi/PycharmProjects/PythonProjectExam/docs/risk_register.md) — Governance and risk register controls.
  * [docs/data_dictionary.md](file:///c:/Users/Mohamed_Yahmadi/PycharmProjects/PythonProjectExam/docs/data_dictionary.md) — Database schema field definitions.
* **Demonstration Video**: The recording script is located in the primary workspace directories under `walkthrough.md`.

---

## 2. Sample Accounts & Presentation Profiles

The EWS enforces simulated Role-Based Access Control (RBAC) via custom request headers. The following accounts are pre-configured for the demo switcher:

1. **System Administrator / Policy Manager**
   * **Simulation Username**: `chaouki_admin`
   * **Role Header**: `X-User-Role: ADMIN`
   * **Privilege**: Modify global system thresholds, view macro outcome ratios, and inspect ingestion logs.
2. **Academic Supervisor / Counselor**
   * **Simulation Username**: `fatma_supervisor`
   * **Role Header**: `X-User-Role: SUPERVISOR`
   * **Privilege**: Read flagged risk registers, log intervention actions, and transition workflow states.
3. **Data Intake Operator**
   * **Simulation Username**: `mohamed_operator`
   * **Role Header**: `X-User-Role: OPERATOR`
   * **Privilege**: Upload raw attendance/grades metrics. Restricted from viewing student cases or policy configurations.

*Note: For the Django administration back-office (`/admin/`), log in using the credentials created via `createsuperuser`.*

---

## 3. Dataset & Ingestion Snapshots

The project operates strictly on **synthetic, anonymized student metrics** to ensure data protection.
* **Database File**: Pre-seeded SQLite database is supplied as `db.sqlite3`.
* **Sample Payload (Valid Ingestion)**:
  ```json
  {
    "student_id": "STD_05",
    "absences": "6",
    "grade_trend": "-1.5"
  }
  ```
* **Failure Injection Payload (Malformed Ingestion)**:
  ```json
  {
    "student_id": "STD_99",
    "absences": "XYZ_INVALID",
    "grade_trend": "-3.5"
  }
  ```

---

## 4. Setup, Run, and Testing Steps

### Backend (Django REST Framework)
Make sure you are in the directory `c:\Users\Mohamed_Yahmadi\PycharmProjects\PythonProjectExam`.

1. **Activate the Virtual Environment**:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
2. **Apply Database Migrations**:
   ```powershell
   python manage.py migrate
   ```
3. **Run Automated Tests**:
   ```powershell
   python manage.py test
   ```
4. **Boot Up Backend server**:
   ```powershell
   python manage.py runserver
   ```
   *The backend runs on `http://127.0.0.1:8000/api/`.*

### Frontend (Vite + React)
Make sure you are in the directory `c:\Users\Mohamed_Yahmadi\WebstormProjects\early-warning`.

1. **Install Node.js Dependencies**:
   ```bash
   npm install
   ```
2. **Verify Code Quality (ESLint)**:
   ```bash
   npm run lint
   ```
3. **Run Development Server**:
   ```bash
   npm run dev
   ```
   *The frontend opens at `http://localhost:5173`.*

---

## 5. Ethics, Data Governance, & Limitations

### Data Privacy & Boundaries
The EWS does not store real student identities or grades. All names (e.g. "Synthetic Student STD_01") and grades are mock data models. Real-world deployment would require explicit parental consent and encryption of local SQL tables.

### Human-in-the-Loop Safeguard
To avoid unfair algorithms or biased alerts, the system does not automatically send alerts. Every classification only serves as an advice matrix. A Supervisor must manually audit the case and log a **minimum 5-word explanation** in the system prior to starting any action.

### Limitations
The quantitative data fields (absences and grade delta) do not capture external factors (family conditions, health problems, transport challenges). Decisions must always involve qualitative interviews.

---

## 6. API Endpoint Specifications

All endpoints are hosted at `http://127.0.0.1:8000/api/`.

### A. Data Ingest (Operator Only)
* **Method**: `POST`
* **Path**: `/api/intake/upload/`
* **Headers**: `X-User-Role: OPERATOR` (implicit in UI)
* **Payload**:
  ```json
  {
    "student_id": "STD_05",
    "absences": "6",
    "grade_trend": "-1.5"
  }
  ```
* **Response (200 OK)**:
  ```json
  {
    "id": 5,
    "student": "STD_05",
    "student_details": {
      "student_id": "STD_05",
      "full_name": "Synthetic Student STD_05",
      "academic_level": "3ème Année"
    },
    "absences_count": 6,
    "grade_trend": -1.5,
    "risk_status": "MEDIUM"
  }
  ```

### B. Dynamic Policy Configuration (Admin Only)
* **Method**: `PUT` / `POST`
* **Path**: `/api/policies/1/`
* **Headers**: `X-User-Role: ADMIN`
* **Payload**:
  ```json
  {
    "high_absences_threshold": 7,
    "medium_absences_threshold": 3,
    "medium_grade_trend_threshold": -2.0
  }
  ```

### C. Log Intervention Plan (Supervisor Only)
* **Method**: `POST`
* **Path**: `/api/interventions/`
* **Headers**: `X-User-Role: SUPERVISOR`
* **Payload**:
  ```json
  {
    "case_record": 1,
    "action_planned": "Organize guidance review session",
    "explanation": "Student has missed class repeatedly due to lack of transport assistance.",
    "workflow_state": "INTERVENTION"
  }
  ```

---

## 7. Slide Presentation Content Outline

Use the content below to populate your presentation slides:

* **Slide 1: Title**
  * *Title*: EWS Monitoring Console
  * *Subtitle*: Tunisian Hope and Future for Children and Youth
  * *Presenter*: Academic Year 2025-2026, SESAME University
* **Slide 2: The Social Problem**
  * *Objective*: Early detection of school dropout risk in secondary schools.
  * *Target Group*: Baccalauréat cycle students (14–19 years).
  * *Key Triggers*: Absenteeism and academic grade decline.
* **Slide 3: Layered Architecture**
  * *Layers*: Data Ingestion (schema checking), Core Database (SQLite/Django), Decision Engine (dynamic rules calculation), Operations (Vite interface).
* **Slide 4: Role-Based Workflow Matrix**
  * *Operator*: Data entry and ingestion validation.
  * *Supervisor*: Logs parent-counselor remediations and manages state machine.
  * *Admin*: Sets threshold limits and monitors macro KPIs.
* **Slide 5: Scenario 1 - Ingestion & Format Failures**
  * *Flow*: Ingesting rows.
  * *Mitigation*: Invalid input strings (e.g. "NOT_A_NUMBER") are handled gracefully on views return 400 Bad Request, keeping servers online.
* **Slide 6: Scenario 2 - Intervention Lifecycle & Security Blocks**
  * *Flow*: Case lifecycles track NEW ➔ IN_REVIEW ➔ INTERVENTION ➔ CLOSED.
  * *Mitigation*: Supervisors must type a 5-word minimum explanation to save actions (blocks opaque automated decisions). Lower-privilege roles attempting access get blocked with 403 Forbidden.
* **Slide 7: Ethical Governance & Limits**
  * *Ethics*: Pre-seeded synthetic identities protect privacy. No automated parent notifications.
  * *Limits*: System metrics do not capture family circumstances. Must be audited by a human counselor.
* **Slide 8: Future Extensions**
  * *Outlook*: Future RAG/AI tools to recommend school strategies.

---

## 8. Demo Video Recording Script

Follow this workflow for your 5-minute project video:

1. **Introduction (0:00 - 1:00)**: Show Vite login panel. Explain the social context: detecting student risk.
2. **Admin Config (1:00 - 2:00)**: Log in as `ADMIN`. Change the dynamic high absences threshold from `5` to `7`. Save config.
3. **Data Intake (2:00 - 3:00)**: Switch to `OPERATOR` role. Register student `STD_05` with `6` absences. Point out that the system dynamically calculates risk as `MEDIUM` (since it is below the new threshold of 7).
4. **Scenario 1 Failure (3:00 - 3:45)**: Press "⚡ Inject Scenario 1 Malformed Data" (inputs alphabetical values). Click submit. Highlight the red error recovery telemetry.
5. **Supervisor Actions & Governance (3:45 - 4:45)**: Switch to `SUPERVISOR` role. Click on case `STD_05`. Try to submit a short 2-word explanation to show the governance check block. Write a valid 5+ word explanation, submit it, and demonstrate the timeline advancing.
6. **Scenario 2 Failure & Logs (4:45 - end)**: Switch back to `OPERATOR` and try to submit the supervisor's form. Highlight the 403 Forbidden RBAC block. Open `early_warning_system.log` and show the recorded events.

---

## 9. File Directory Layouts

### Backend Project Repository
```text
PythonProjectExam/
├── manage.py
├── db.sqlite3
├── early_warning_system.log
├── README.md
├── docs/
│   ├── problem_statement.md
│   ├── roles_matrix.md
│   ├── state_machine.md
│   ├── risk_register.md
│   └── data_dictionary.md
├── config/
│   ├── settings.py
│   └── urls.py
└── early_warning/
    ├── models.py
    ├── serializers.py
    ├── views.py
    └── tests.py
```

### Frontend Project Repository
```text
early-warning/
├── package.json
├── index.html
├── vite.config.js
└── src/
    ├── App.jsx
    ├── main.jsx
    ├── context/
    │   └── AuthContext.jsx
    └── pages/
        ├── Login.jsx
        ├── OperatorHub.jsx
        ├── SupervisorHub.jsx
        └── AdminHub.jsx
```

---

## 10. Troubleshooting and FAQ

* **CORS Block Errors**: Ensure that `corsheaders` is the first middleware loaded in `config/settings.py` and that the Vite client port (normally `5173`) is whitelisted in `CORS_ALLOWED_ORIGINS`.
* **Execution Policy Blocks (Windows)**: If `npm run dev` or environment script triggers an execution restriction block, launch command prompts using `cmd.exe /c` or configure ExecutionPolicies:
  ```powershell
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
  ```
* **Database Reset**: To wipe out test configurations and reinitialize schemas:
  ```bash
  rm db.sqlite3
  python manage.py makemigrations
  python manage.py migrate
  ```

