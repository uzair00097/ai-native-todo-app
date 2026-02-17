# Auth Skill — Authentication & Authorization Runbook

## Overview

This skill covers user authentication for the todo app: sign-up, sign-in, JWT token management, and protected route enforcement. Auth is planned for **Phase III** — this runbook prepares patterns so implementation is consistent when activated.

## Tech Stack

| Tool | Purpose |
|---|---|
| Better Auth | Auth framework (client + server) |
| python-jose | JWT encode/decode on FastAPI backend |
| bcrypt / passlib | Password hashing |
| SQLModel | User model persistence |

## User Model

Extend the existing SQLModel pattern from `backend/src/todo_api/models.py`:

```python
class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    display_name: str | None = None
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
```

Follow the existing dual-model pattern:
- `UserCreate(BaseModel)` — sign-up input (email, password, display_name)
- `UserResponse(BaseModel)` — output (id, email, display_name, created_at) with `model_config = {"from_attributes": True}`

## Password Hashing

Use bcrypt via passlib (consistent with Python ecosystem):

```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(plain: str) -> str:
    return pwd_context.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)
```

Place in `backend/src/todo_api/auth.py`.

## JWT Token Flow

```python
from jose import jwt, JWTError

def create_access_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "email": email,
        "exp": datetime.now(UTC) + timedelta(minutes=settings.jwt_expiry_minutes),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm="HS256")

def decode_token(token: str) -> dict:
    return jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
```

Configuration in `backend/src/todo_api/config.py`:
- `jwt_secret`: loaded from `JWT_SECRET` env var (no default — must be set)
- `jwt_expiry_minutes`: default 60

## Protected Route Pattern

Follow the existing `Depends()` pattern from `backend/src/todo_api/router.py`:

```python
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: Session = Depends(get_session),
) -> User:
    try:
        payload = decode_token(token)
        user = session.get(User, int(payload["sub"]))
        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

Add to protected endpoints: `current_user: User = Depends(get_current_user)`

## Better Auth Client (Frontend)

In `frontend/src/lib/auth.ts`:

```typescript
import { createAuthClient } from "better-auth/client";

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
});
```

## Auth Routes

| Method | Path | Purpose |
|---|---|---|
| POST | `/api/v1/auth/signup` | Create account |
| POST | `/api/v1/auth/signin` | Get JWT |
| POST | `/api/v1/auth/refresh` | Refresh token |
| GET | `/api/v1/auth/me` | Current user info |

## Task Ownership

When auth is active, add `owner_id: int | None` to the `Task` model and filter queries by authenticated user.

## Quality Checks

Before committing auth changes:
1. `cd backend && uv run pytest` — all tests pass
2. `cd backend && uv run mypy src/` — no type errors
3. `cd backend && uv run ruff check src/` — no lint issues
4. Verify no secrets in committed files (JWT_SECRET must come from env)
5. Verify password is never logged or returned in responses
