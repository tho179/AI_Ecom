User Service

Features:
- JWT Authentication (access + refresh)
- RBAC (role-based access)
- Refresh token stored in Redis
- User profile and address management

Run:
  pip install -r requirements.txt
  uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
# User Service

## Responsibility
- User registration and login profile management
- Addresses, preferences, and account settings
- Role and identity-related profile data

## APIs
- `GET /users/{id}`
- `PUT /users/{id}`
- `GET /users/{id}/addresses`
- `POST /users/{id}/addresses`

## Database
- PostgreSQL

## Communication
- REST for public profile operations
- gRPC for internal profile lookups
- Publishes `UserRegistered` and `UserUpdated`
