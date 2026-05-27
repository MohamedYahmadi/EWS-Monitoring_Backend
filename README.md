# Early Warning System Backend

A Django REST Framework backend for an Early Warning System that helps identify at-risk students, record case data, and manage intervention plans.  
This backend is designed to support a frontend application and demonstrates data ingestion, automated risk scoring, role-based access control, and observability through structured logging.

## Project Overview

This backend provides a structured API for:

- Managing students
- Ingesting case records
- Automatically calculating risk levels
- Creating intervention plans
- Preventing unauthorized intervention actions
- Logging important system events

The system is organized around three main domain entities:

- **Student** — stores synthetic student identifiers
- **CaseRecord** — stores weekly performance indicators and risk status
- **InterventionPlan** — stores supervisor actions and workflow state

---

## Features

- REST API built with Django REST Framework
- CORS support for frontend integration
- SQLite database for simple local setup
- Automatic risk calculation based on absences and grade trend
- Input validation for data ingestion
- Role-based access control simulation using request headers
- Structured logging to file and console

---

## Architecture

The backend follows a layered structure:

### 1. Configuration Layer
Located in `config/`

- `settings.py`  
  Contains Django configuration, installed apps, middleware, database settings, CORS settings, and logging.
- `urls.py`  
  Routes `/api/` requests to the application URLs.

### 2. Application Layer
Located in `early_warning/`

- `models.py`  
  Defines the core domain models:
  - `Student`
  - `CaseRecord`
  - `InterventionPlan`

- `serializers.py`  
  Converts model data to and from JSON for API responses and requests.

- `views.py`  
  Contains the API endpoints:
  - `StudentViewSet`
  - `CaseRecordViewSet`
  - `InterventionPlanViewSet`
  - `DataIntakeUploadView`

- `urls.py`  
  Registers API routes using Django REST Framework routers.

- `admin.py`  
  Registers the models in the Django admin interface.

### 3. Data Layer
- SQLite database: `db.sqlite3`
- Migration files under `early_warning/migrations/`

### 4. Observability Layer
- Logging is configured in `config/settings.py`
- Runtime logs are written to `early_warning_system.log`

---

## API Endpoints

All API endpoints are available under:

```text
http://127.0.0.1:8000/api/
