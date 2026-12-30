# Python Full-Stack Interview Questions and Answers

## 1. What is a full-stack Python application?

A full-stack application uses Python on the backend, a database for storage, and an HTTP client such as HTML, JavaScript or a frontend framework for the user interface.

Example flow:

```text
Browser -> JavaScript fetch -> FastAPI -> MySQL -> API JSON -> Browser
```

## 2. What is REST?

REST is an architectural style for APIs that uses HTTP methods and resource URLs.

Common methods:

- `GET`: read
- `POST`: create
- `PUT`: replace or update fields
- `PATCH`: partially update
- `DELETE`: remove

## 3. What is FastAPI?

FastAPI is a Python web framework for building APIs. It uses type hints, Pydantic and ASGI.

Example:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}
```

## 4. What is ASGI?

ASGI is an asynchronous server interface for Python web applications. Uvicorn is an ASGI server that runs FastAPI.

## 5. What is Uvicorn?

Uvicorn is a lightweight ASGI server.

```powershell
python -m uvicorn main:app --reload
```

- `main`: Python module
- `app`: FastAPI object
- `--reload`: restart after code changes

## 6. What is Pydantic?

Pydantic validates and serializes Python data models.

```python
from pydantic import BaseModel, EmailStr


class Customer(BaseModel):
    firstname: str
    lastname: str
    emailid: EmailStr
```

## 7. GET vs POST

`GET` retrieves data and normally has no body.

`POST` submits data to create a resource.

```python
@app.get("/api/customers")
def list_customers():
    return []


@app.post("/api/customers")
def create_customer(data: Customer):
    return data
```

## 8. PUT vs PATCH

`PUT` sends the desired resource state or update data.

`PATCH` sends only fields that should change.

This project uses `PUT` with optional Pydantic fields.

## 9. What is CORS?

CORS is browser security that controls cross-origin requests.

Without CORS, a frontend on one origin may be blocked from calling an API on another origin.

## 10. What is SQL injection?

SQL injection occurs when untrusted input changes SQL structure.

Safe example:

```python
cursor.execute(
    "SELECT * FROM customers WHERE emailid = %s",
    (email,),
)
```

Unsafe example:

```python
cursor.execute(
    f"SELECT * FROM customers WHERE emailid = '{email}'"
)
```

## 11. What is a primary key?

A primary key uniquely identifies a row. This project uses `id` as an integer auto-increment primary key.

## 12. What is a foreign key?

A foreign key references the primary key of another table and helps maintain relationships.

Example:

```sql
CREATE TABLE orders (
    id INT PRIMARY KEY,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);
```

## 13. What is ACID?

ACID describes database transaction reliability:

- Atomicity
- Consistency
- Isolation
- Durability

## 14. What is a transaction?

A transaction groups database operations that succeed or fail together.

```python
connection.commit()
connection.rollback()
```

## 15. What is a virtual environment?

A virtual environment is an isolated Python package environment.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 16. What is `requirements.txt`?

It lists the Python packages required by the project.

```text
fastapi
uvicorn[standard]
mysql-connector-python
email-validator
python-dotenv
```

## 17. What is an environment variable?

An environment variable stores configuration outside source code.

```text
DB_HOST=localhost
DB_PASSWORD=secret
```

In Python:

```python
import os

database_password = os.getenv("DB_PASSWORD", "")
```

## 18. What is JavaScript `fetch()`?

`fetch()` makes HTTP requests from the browser.

```javascript
const response = await fetch("/api/customers");
const customers = await response.json();
```

## 19. What is JSON?

JSON is a text format for exchanging structured data.

```json
{
  "firstname": "Anjana",
  "lastname": "Magadum"
}
```

## 20. What is async/await?

`async` defines an asynchronous function. `await` waits for an asynchronous operation.

```javascript
async function loadCustomers() {
    const response = await fetch("/api/customers");
    return response.json();
}
```

## 21. What is a closure?

A closure is a function that retains access to variables from its outer scope.

```python
def multiplier(number):
    def multiply(value):
        return value * number
    return multiply
```

## 22. Difference between list and tuple

List is mutable:

```python
items = [1, 2]
items.append(3)
```

Tuple is immutable:

```python
items = (1, 2)
```

## 23. Difference between `==` and `is`

`==` compares values.

`is` compares object identity.

```python
a = [1, 2]
b = [1, 2]

print(a == b)  # True
print(a is b)  # False
```

## 24. What are `*args` and `**kwargs`?

`*args` collects positional arguments.

`**kwargs` collects named arguments.

```python
def example(*args, **kwargs):
    print(args)
    print(kwargs)
```

## 25. What are decorators?

Decorators wrap or modify functions.

FastAPI routes use decorators:

```python
@app.get("/health")
def health():
    return {"status": "ok"}
```

## 26. What is dependency injection?

Dependency injection provides required objects or services to functions from outside.

FastAPI supports dependencies with `Depends()` and is commonly used for database sessions and authentication.

## 27. What is a database migration?

A migration is a versioned database schema change.

Tools include Alembic and SQLAlchemy.

## 28. What is SQLAlchemy?

SQLAlchemy is a Python SQL toolkit and ORM.

It helps write Python database models and queries instead of only raw SQL.

## 29. What is an ORM?

An ORM maps database tables to Python classes.

Advantages:

- Reusable Python models
- Less repeated SQL
- Portable query APIs

Disadvantages:

- Additional learning
- Possible inefficient generated SQL

## 30. What is authentication?

Authentication proves who a user is.

Common methods:

- Session cookies
- JWT
- OAuth
- API keys

## 31. What is authorization?

Authorization decides what an authenticated user may do.

Example: An administrator may delete customers, but a standard user may only read them.

## 32. How should passwords be stored?

Never store plain text passwords. Hash and salt them using Argon2 or bcrypt.

Example library:

```text
argon2-cffi
```

## 33. What is HTTPS?

HTTPS encrypts communication between browser and server using TLS.

## 34. What is unit testing?

Unit testing verifies one small function or component in isolation.

Example with pytest:

```python
def add(a, b):
    return a + b


def test_add():
    assert add(2, 3) == 5
```

## 35. How can FastAPI APIs be tested?

FastAPI uses Starlette's test client or an HTTPX async client.

Example concept:

```python
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

## 36. What is a 404 error?

A `404 Not Found` response means the requested resource or route does not exist.

## 37. What is a 409 error?

A `409 Conflict` response means the request conflicts with existing state, such as a duplicate email.

## 38. What is HTTP 401 vs 403?

- `401 Unauthorized`: authentication is missing or invalid
- `403 Forbidden`: authenticated user does not have permission

## 39. What is rate limiting?

Rate limiting limits how many requests a client may make in a time period.

It helps protect login, registration and public APIs from abuse.

## 40. How would you deploy this project?

Typical deployment:

1. Provision a Linux server.
2. Install Python and MySQL.
3. Create a virtual environment.
4. Configure environment variables.
5. Run Uvicorn with a process manager or Gunicorn.
6. Put Nginx or another reverse proxy in front.
7. Configure HTTPS.
8. Run database migrations.
9. Set logs and health monitoring.
