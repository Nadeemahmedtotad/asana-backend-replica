Asana Backend Replica
====================

This project is a backend service that replicates the core functionality and API
surface of the Asana platform, strictly following Asana’s official OpenAPI
specification.

The system is designed to be:
- OpenAPI-driven
- Schema-validated
- Dockerized
- Scalable and reusable for similar products (e.g. Jira)

--------------------------------------------------
Architecture Overview
--------------------------------------------------

1. OpenAPI-driven Infrastructure
--------------------------------
- The official Asana OpenAPI spec (asana_oas.yaml) is parsed at startup.
- All 200+ API endpoints are dynamically registered.
- Each request is dispatched via a generic OpenAPI router.
- Operation metadata (method, path, schema) is centrally stored.

Key components:
- apps/openapi/parser.py
- apps/openapi/registry.py
- apps/openapi/views.py

This ensures:
- Complete API coverage
- No missing or undocumented endpoints
- Easy extension to other OpenAPI-based products

--------------------------------------------------

2. Database Design
------------------
- Django ORM models represent persistable Asana entities.
- Relationships are enforced using ForeignKey and ManyToManyField.
- Schema design follows Asana’s real-world semantics
  (e.g. Task → Project → Workspace).

Examples:
- Workspace → Project (FK)
- Project → Task (FK)
- Task ↔ Tag (M2M)
- Task ↔ User (followers, assignees)

Non-persistable OpenAPI schemas (request-only, response-only, wrappers)
are intentionally NOT mapped to database tables.

--------------------------------------------------

3. Schema-Level Validation (Database)
------------------------------------
A custom validation framework verifies that Django models correctly
implement the OpenAPI schema:

Validations include:
- Model existence
- Field presence
- Required vs optional fields
- Data type compatibility
- ForeignKey relationships
- Many-to-many relationships

Command:
    docker-compose exec web python manage.py validate_schema

Output:
    ✅ OpenAPI persistable schemas are supported by Django models

This guarantees that database design remains compliant as APIs evolve.

--------------------------------------------------

4. API Response Validation
-------------------------
Every API response can be validated against the OpenAPI schema.

- Response payloads are checked using jsonschema
- Required fields, types, and structure are enforced
- Validation can be enabled during development and testing

This prevents silent schema drift and ensures strict API compatibility.

--------------------------------------------------

5. Automated Testing
-------------------

Test layers implemented:

1. Smoke Tests
   - Endpoint availability
   - Authentication enforcement

2. Contract Tests
   - API responses validated against OpenAPI schemas
   - One test covers 200+ endpoints

3. Functional Tests
   - Core workflows (create/list tasks)
   - Foreign key and M2M relationships

Run tests:
    docker-compose exec web pytest -v

MySQL test database handling:
- Tests reuse the existing database (no test DB creation).
- Configured via pytest.ini and Django TEST settings.

--------------------------------------------------

6. Dockerized Execution
----------------------

Start the system:
    docker-compose up -d

Services:
- MySQL 8
- Django backend

API available at:
    http://localhost:8000

--------------------------------------------------

7. Reusability for Jira or Similar Products
-------------------------------------------

Reusable components:
- OpenAPI parser and registry
- Generic OpenAPI router
- Schema validation framework
- API contract testing framework
- Docker setup
- Test architecture

What would change for Jira:
- Replace OpenAPI spec file
- Re-map persistable entities (Jira has different domain semantics)
- Adjust authentication model

What is NOT reusable:
- Asana-specific business rules
- Asana-specific derived fields
- Asana-specific entity semantics (e.g. task-project relationship model)

Overall, ~70–80% of the infrastructure is reusable.

--------------------------------------------------

Conclusion
----------
This project demonstrates a production-grade, OpenAPI-first backend
architecture with strong guarantees around correctness, scalability,
and long-term maintainability.

