# Auth System with FastAPI

## Overview

This project provides a lightweight authentication service built with FastAPI and JSON Web Tokens (JWT). It exposes endpoints for issuing refresh tokens, exchanging them for access tokens, and decoding token payloads. The implementation is intentionally simple and suitable as a foundation for a production-grade authentication service.

## Purpose

The service is designed to demonstrate a minimal JWT-based authentication flow with:

- Refresh-token issuance at registration
- Access-token issuance during login
- Token payload inspection for debugging and validation
- Environment-based configuration for security settings

## Architecture

The application follows a modular structure that separates concerns into distinct layers:

- `main.py`: Application bootstrap and router registration
- `app/core/config.py`: Centralized application settings
- `app/routers/auth.py`: HTTP endpoints for authentication operations
- `app/services/auth_service.py`: Business logic for authentication workflows
- `app/auth/jwt_handler.py`: JWT creation and decoding utilities
- `app/schemas/token.py`: Pydantic models for request and response payloads

## Technology Stack

- Python 3.10+
- FastAPI
- Pydantic
- python-jose
- python-dotenv
- pydantic-settings
- Uvicorn

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install fastapi uvicorn python-jose python-dotenv pydantic-settings
```

4. Configure environment variables in a `.env` file.

## Environment Configuration

The service expects the following environment variables:

| Variable | Description | Required |
| --- | --- | --- |
| `SECRET_KEY` | Secret key used to sign and verify JWTs | Yes |
| `ALGORITHM` | JWT signing algorithm | Yes |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Lifetime of access tokens | No |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Lifetime of refresh tokens | No |
| `DATABASE_URL` | Reserved for future persistence integration | No |

Example:

```env
SECRET_KEY=your-super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
DATABASE_URL=
```

## Running the Application

Start the service with:

```bash
uvicorn main:app --port 8000 --reload
```

The API will be available at:

- http://127.0.0.1:8000/docs for Swagger UI
- http://127.0.0.1:8000/redoc for ReDoc

## API Reference

### 1. Register User

Creates a refresh token for the supplied subject.

- Method: `POST`
- Path: `/api/v1/register`
- Query Parameter: `subject`

Example:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/register?subject=alice"
```

Response:

```json
{
  "token": "<refresh-token>",
  "token_type": "refresh"
}
```

### 2. Login

Issues an access token after validating the supplied refresh token.

- Method: `POST`
- Path: `/api/v1/login`
- Query Parameters: `subject`, `refresh_token`

Example:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/login?subject=alice&refresh_token=<refresh-token>"
```

Response:

```json
{
  "token": "<access-token>",
  "token_type": "access"
}
```

### 3. Retrieve Token Payload

Decodes and returns the payload embedded in a token.

- Method: `GET`
- Path: `/api/v1/token_payload`
- Query Parameter: `token`

Example:

```bash
curl "http://127.0.0.1:8000/api/v1/token_payload?token=<token>"
```

## Security Notes

This implementation provides a foundational JWT workflow, but it is not yet production-ready in its current form. The following items should be addressed before deployment in a real environment:

- Persistent user storage with password hashing
- Token revocation or blacklisting support
- Refresh-token rotation
- Rate limiting and abuse protection
- Proper logging and monitoring
- HTTPS enforcement
- Secrets management through a dedicated vault or secret store

## Current Limitations

The current service does not:

- Store users in a database
- Validate passwords
- Support role-based access control
- Persist sessions or revoke issued tokens

## Suggested Production Enhancements

For production deployment, consider the following improvements:

1. Replace the current placeholder authentication flow with a database-backed identity model.
2. Use hashed passwords and secure user registration workflows.
3. Add refresh-token rotation and revocation.
4. Introduce middleware for authentication and authorization checks.
5. Add unit and integration tests for all auth flows.
6. Configure structured logging and observability.

## License

This project is intended for educational and development use. Adapt it as needed for your own applications.
