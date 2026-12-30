# Project Interview Questions and Answers

This guide covers the FastAPI, JavaScript, HTML, CSS and MySQL customer CRUD project.

## 1. What does this project do?

It manages customer records. The frontend sends HTTP requests to FastAPI, FastAPI validates the request and calls Python database functions, and the functions perform SQL operations in MySQL.

## 2. What is the database name?

The database name is `CRUD python`.

## 3. What is the table name and structure?

The table name is `customers`. It contains:

```text
id
firstname
lastname
emailid
password
```

`id` is the primary key and `emailid` is unique.

## 4. What CRUD operations are implemented?

| Operation | HTTP method | Endpoint |
|---|---|---|
| Create | POST | `/api/customers` |
| Read all | GET | `/api/customers` |
| Read one | GET | `/api/customers/{id}` |
| Update | PUT | `/api/customers/{id}` |
| Delete | DELETE | `/api/customers/{id}` |

## 5. What happens when the server starts?

FastAPI calls `initialize_database()`. That function creates the database, renames an old `users` table when required, and creates the `customers` table when missing.

## 6. How does Pydantic validation work?

`UserInput` defines the expected request fields and types:

```python
class UserInput(BaseModel):
    firstname: str
    lastname: str
    emailid: EmailStr
    password: str
```

FastAPI automatically validates the JSON body before calling the route function.

## 7. How does the frontend call the API?

The browser uses JavaScript `fetch()`:

```javascript
const response = await fetch("/api/customers");
const customers = await response.json();
```

For POST requests, it also sets `Content-Type: application/json` and sends JSON in the request body.

## 8. What is CORS?

CORS controls which websites may call an API. The project has CORS middleware enabled for development:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

For production, replace `*` with the real frontend domain.

## 9. Why is a unique email column useful?

It prevents duplicate customer accounts with the same email. MySQL raises an integrity error, and the backend converts it to HTTP `409 Conflict`.

## 10. Why should `password` not be plain text in production?

Plain-text passwords can be exposed if the database is stolen or backups are accessed. Production systems hash passwords using bcrypt or Argon2.

## 11. What HTTP status codes does the project use?

| Status | Meaning |
|---|---|
| 200 | Successful read or update |
| 201 | Customer created |
| 400 | Missing update fields |
| 404 | Customer or route not found |
| 409 | Duplicate email or integrity conflict |

## 12. How does registration validate passwords?

The frontend compares password and confirm-password values:

```javascript
if (password !== confirmPassword) {
    setRegistrationStatus("Passwords do not match.", true);
    return;
}
```

## 13. How does unknown URL fallback work?

Unknown API URLs beginning with `/api/` return JSON `404`.

Unknown browser pages are handled by the exception handler and return the main HTML page. This prevents an unrelated blank 404 page.

## 14. What happens during create?

The frontend sends a POST request.

FastAPI validates the request.

`create_customer()` executes an `INSERT` statement.

The database generates an ID.

The API reads and returns the created customer.

Example SQL:

```sql
INSERT INTO customers (firstname, lastname, emailid, password)
VALUES ('Anjana', 'Magadum', 'anjana@example.com', 'test123');
```

## 15. What happens during update?

The frontend sends a PUT request to `/api/customers/{id}`.

FastAPI checks whether the customer exists.

`update_customer()` builds only the fields submitted by the client and runs `UPDATE`.

Example SQL:

```sql
UPDATE customers
SET firstname = 'Updated Name'
WHERE id = 1;
```

## 16. What happens during delete?

The frontend sends a DELETE request.

The database executes:

```sql
DELETE FROM customers WHERE id = 1;
```

The backend checks `cursor.rowcount` to determine whether a row was deleted.

## 17. Why use parameterized SQL?

Parameterized SQL prevents SQL injection:

```python
cursor.execute(
    "SELECT * FROM customers WHERE id = %s",
    (customer_id,),
)
```

Do not format customer input directly into SQL:

```python
# Unsafe
cursor.execute(f"SELECT * FROM customers WHERE id = {customer_id}")
```

## 18. Why close database cursors and connections?

Closing resources returns connections and memory to the system. It prevents connection exhaustion and resource leaks.

## 19. What is the role of `mysql-connector-python`?

It is the Python database driver that:

- Opens MySQL connections
- Executes SQL statements
- Retrieves and commits results
- Reports MySQL errors

## 20. How would you improve this project?

- Add password hashing
- Add authentication and JWT sessions
- Add server-side pagination
- Add search and sorting
- Add unit and API tests
- Use SQLAlchemy for larger applications
- Add Alembic migrations
- Use Docker and Docker Compose
- Add logging and monitoring
- Use Nginx for deployment
