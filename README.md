# FastAPI, HTML, JavaScript and MySQL Customer CRUD Project

This project is a simple full-stack customer management application. It uses:

- HTML and CSS for the user interface
- JavaScript for API requests and navigation
- FastAPI for REST APIs
- Python for application and database functions
- MySQL for permanent data storage

The application provides a customer directory, add/edit/delete operations, and a registration form on one page.

## Project features

- Create, view, update and delete customers
- Customer registration form
- Password confirmation in the registration form
- Responsive desktop and mobile layout
- MySQL database and table setup
- FastAPI automatic API documentation
- JSON API responses
- Friendly fallback for unknown browser URLs
- Simple SQL queries that are easy to understand

## Technologies used

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| Database | MySQL |
| Database driver | mysql-connector-python |
| Configuration | python-dotenv |

## Project structure

```text
.
|-- main.py
|-- database.py
|-- schema.sql
|-- requirements.txt
|-- .env.example
|-- static/
|   |-- index.html
|   |-- styles.css
|   `-- app.js
|-- README.md
|-- PROJECT_INTERVIEW.md
`-- PYTHON_FULLSTACK_INTERVIEW.md
```

## Database configuration

Database name:

```text
CRUD python
```

Table name:

```text
customers
```

Table columns:

| Column | SQL type | Rules |
|---|---|---|
| id | INT | Primary key, auto increment |
| firstname | VARCHAR(100) | Required |
| lastname | VARCHAR(100) | Required |
| emailid | VARCHAR(255) | Required, unique |
| password | VARCHAR(255) | Required |

The `id` column identifies each customer.

## 1. Install MySQL

### Windows

Install MySQL Community Server or use MySQL Workbench with a MySQL server.

During installation:

1. Start the MySQL server.
2. Remember the `root` password.
3. Confirm that MySQL is running on port `3306`.

### Verify MySQL

Open PowerShell and run:

```powershell
mysql --version
```

Connect using the root account:

```powershell
mysql -u root -p
```

Enter the MySQL password when prompted.

Connect with a custom account:

```powershell
mysql -u your_username -p -h localhost -P 3306
```

Useful MySQL commands:

```sql
SHOW DATABASES;
USE `CRUD python`;
SHOW TABLES;
SELECT * FROM customers;
DESCRIBE customers;
```

Exit MySQL:

```sql
EXIT;
```

## 2. Create the database

### Method 1: FastAPI automatic setup

The application calls `initialize_database()` during startup. It creates the database and `customers` table automatically.

If an old `users` table exists and no `customers` table exists, the startup code renames it:

```sql
RENAME TABLE users TO customers;
```

### Method 2: Run `schema.sql`

Open `schema.sql` in MySQL Workbench and run it.

The file contains:

```sql
CREATE DATABASE IF NOT EXISTS `CRUD python`;

USE `CRUD python`;

CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    firstname VARCHAR(100) NOT NULL,
    lastname VARCHAR(100) NOT NULL,
    emailid VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);
```

Run it from MySQL command-line client:

```sql
SOURCE C:/full/path/to/schema.sql;
```

## 3. Install Python

Confirm Python is installed:

```powershell
python --version
```

Python 3.9 or newer is recommended.

Open the project directory:

```powershell
cd C:\Users\HP\CRUD-tasks-using-html-js-python-MySQL-without-AI
```

## 4. Create a virtual environment

Create the environment:

```powershell
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks the activation script:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Command Prompt alternative:

```bat
.venv\Scripts\activate.bat
```

Confirm the environment is active. The prompt should begin with `(.venv)`.

## 5. Install Python packages

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The dependencies are:

```text
fastapi
uvicorn[standard]
mysql-connector-python
email-validator
python-dotenv
```

## 6. Configure MySQL connection

Copy the environment example:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:

```text
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=CRUD python
```

Example for an empty root password:

```text
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=CRUD python
```

Do not commit `.env` to Git.

## 7. Run the application

Activate the environment:

```powershell
.venv\Scripts\Activate.ps1
```

Run FastAPI:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Open:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

Alternative documentation:

```text
http://127.0.0.1:8000/redoc
```

Run on another port if port `8000` is occupied:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8001
```

Stop the server with:

```text
Ctrl+C
```

## 8. API endpoints

| Operation | Method | URL |
|---|---|---|
| Health check | GET | `/health` |
| List customers | GET | `/api/customers` |
| Get customer | GET | `/api/customers/{id}` |
| Create customer | POST | `/api/customers` |
| Update customer | PUT | `/api/customers/{id}` |
| Delete customer | DELETE | `/api/customers/{id}` |

## 9. Example API requests

### Health check

PowerShell:

```powershell
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/health"
```

### Create a customer

PowerShell:

```powershell
$body = @{
    firstname = "Anjana"
    lastname = "Magadum"
    emailid = "anjana@example.com"
    password = "test123"
} | ConvertTo-Json

Invoke-RestMethod `
    -Method Post `
    -Uri "http://127.0.0.1:8000/api/customers" `
    -ContentType "application/json" `
    -Body $body
```

JSON body:

```json
{
  "firstname": "Anjana",
  "lastname": "Magadum",
  "emailid": "anjana@example.com",
  "password": "test123"
}
```

### Read all customers

```powershell
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/api/customers"
```

### Read one customer

```powershell
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/api/customers/1"
```

### Update a customer

```powershell
$body = @{
    firstname = "Updated Name"
} | ConvertTo-Json

Invoke-RestMethod `
    -Method Put `
    -Uri "http://127.0.0.1:8000/api/customers/1" `
    -ContentType "application/json" `
    -Body $body
```

### Delete a customer

```powershell
Invoke-RestMethod -Method Delete -Uri "http://127.0.0.1:8000/api/customers/1"
```

## 10. Frontend implementation

The HTML file is [static/index.html](static/index.html).

It contains:

- Customers navigation
- Add customer form
- Registration form
- Customer table
- Edit and delete buttons

Example fetch request:

```javascript
async function loadCustomers() {
    const response = await fetch("/api/customers");
    const customers = await response.json();
    console.log(customers);
}
```

Example create request:

```javascript
async function createCustomer(payload) {
    const response = await fetch("/api/customers", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    });

    return response.json();
}
```

Example password confirmation:

```javascript
const password = document.querySelector("#register-password").value;
const confirmPassword =
    document.querySelector("#register-confirm-password").value;

if (password !== confirmPassword) {
    alert("Passwords do not match.");
}
```

## 11. Backend implementation

Example FastAPI route:

```python
@app.get("/api/customers")
def list_customers():
    return get_all_customers()
```

Example Pydantic input model:

```python
class UserInput(BaseModel):
    firstname: str
    lastname: str
    emailid: EmailStr
    password: str
```

Example create route:

```python
@app.post("/api/customers", status_code=201)
def add_customer(customer: UserInput):
    return create_customer(
        customer.firstname.strip(),
        customer.lastname.strip(),
        str(customer.emailid).strip(),
        customer.password,
    )
```

## 12. Database implementation

Example MySQL connection:

```python
connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="",
    database="CRUD python",
)
```

Read customers:

```sql
SELECT id, firstname, lastname, emailid
FROM customers
ORDER BY id;
```

Create one customer:

```sql
INSERT INTO customers
    (firstname, lastname, emailid, password)
VALUES
    ('Anjana', 'Magadum', 'anjana@example.com', 'test123');
```

Update one customer:

```sql
UPDATE customers
SET firstname = 'Updated Name'
WHERE id = 1;
```

Delete one customer:

```sql
DELETE FROM customers
WHERE id = 1;
```

## 13. Security recommendations

This project is suitable for learning but should not store plain-text passwords.

For production:

1. Hash passwords using bcrypt or Argon2.
2. Never return passwords in API responses.
3. Restrict CORS origins.
4. Use environment secrets.
5. Validate and sanitize all input.
6. Use HTTPS.
7. Use authentication and authorization.
8. Add rate limiting for login and registration.

## 14. Troubleshooting

### Access denied for user

```text
Access denied for user 'root'@'localhost'
```

Check:

```text
DB_USER
DB_PASSWORD
DB_HOST
DB_PORT
```

Test the password:

```powershell
mysql -u root -p
```

### Unknown database

Check database spelling, including spaces:

```sql
SHOW DATABASES;
CREATE DATABASE IF NOT EXISTS `CRUD python`;
```

### Table does not exist

```sql
USE `CRUD python`;
SHOW TABLES;
```

Create the table:

```powershell
mysql -u root -p < schema.sql
```

### Module not found

Activate `.venv` and install requirements:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### ERR_CONNECTION_REFUSED

This means FastAPI is not running or it is running on another port.

Start it again:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Check the server:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/health"
```

### Static CSS or JavaScript 404

Do not open `static/index.html` directly. Open:

```text
http://127.0.0.1:8000
```

Confirm these URLs return `200 OK`:

```text
http://127.0.0.1:8000/static/styles.css
http://127.0.0.1:8000/static/app.js
```

### Duplicate email error

`emailid` is unique. Use a different email address or update/delete the existing customer.

### Port already in use

Use another port:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8001
```

## Interview preparation

- [Project interview questions and answers](PROJECT_INTERVIEW.md)
- [Python full-stack interview questions and answers](PYTHON_FULLSTACK_INTERVIEW.md)
