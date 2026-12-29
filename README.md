# CRUD-tasks-using-html-js-python-MySQL-without-AI
# FastAPI MySQL CRUD Customer Project

A single-page CRUD application built with HTML, CSS, JavaScript, FastAPI, and MySQL.

## Features

- Create, read, update, and delete customers from one page
- Simple REST API endpoints
- Easy-to-read SQL queries
- Automatic database and table setup
- Responsive navigation and layout
- Friendly fallback behavior for unknown page URLs
- Customer registration form

## Database

Database name:

```text
CRUD python
```

Table name:

```text
customers
```

Columns:

| Column | Type |
|---|---|
| id | Integer, primary key, auto increment |
| firstname | VARCHAR(100), required |
| lastname | VARCHAR(100), required |
| emailid | VARCHAR(255), required, unique |
| password | VARCHAR(255), required |

The `id` column is added for identifying and editing customers. The four requested data columns are included exactly as specified.

If the database previously contains a `users` table, the application automatically renames it to `customers` when it starts and no `customers` table exists.

## Prerequisites

Install these before starting:

1. Python 3.9 or newer
2. MySQL Server or MySQL Community Server
3. A MySQL user with permission to create a database and table

## Configure MySQL

Start MySQL and sign in.

### Connect to MySQL from PowerShell

For the default MySQL `root` user:

```powershell
mysql -u root -p
```

Enter the MySQL root password when prompted.

For a custom MySQL user:

```powershell
mysql -u your_username -p -h localhost -P 3306
```

After connecting, verify the server and select the project database:

```sql
SELECT DATABASE();
SHOW DATABASES;
USE `CRUD python`;
SHOW TABLES;
SELECT * FROM customers;
```

### Option 1: Use MySQL Workbench

1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Open `schema.sql`.
4. Run the complete script.

### Option 2: Use the MySQL command line

Run:

```powershell
mysql -u root -p
```

Then enter:

```sql
source C:/Users/HP/CRUD-tasks-using-html-js-python-MySQL-without-AI/schema.sql
```

If MySQL does not accept the path format, run SQL commands from inside MySQL Workbench instead.

## Install and Run

Open PowerShell in the project folder, then run:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks virtual environment activation, use:

```powershell
.venv\Scripts\activate.bat
```

The application defaults to these MySQL settings:

- Host: `localhost`
- Port: `3306`
- User: `root`
- Password: empty
- Database: `CRUD python`

To use different values, copy the example environment file:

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

## Run the Project

Open PowerShell in the project folder and run:

```powershell
.venv\Scripts\Activate.ps1
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

If the virtual environment was not created yet:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Then open:

```text
http://127.0.0.1:8000
```

Do not open `static/index.html` directly through a `file://` URL. Open the application through the FastAPI server URL above. The browser console errors shown for `file:///.../static/styles.css` or `file:///.../static/app.js` mean the file was opened outside FastAPI.

Open:

```text
http://127.0.0.1:8000
```

The API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API Routes

| Operation | Method | URL |
|---|---|---|
| Health check | GET | `/health` |
| List customers | GET | `/api/customers` |
| Get one customer | GET | `/api/customers/{id}` |
| Create customer | POST | `/api/customers` |
| Update customer | PUT | `/api/customers/{id}` |
| Delete customer | DELETE | `/api/customers/{id}` |

Example create request:

```json
{
  "firstname": "Anjana",
  "lastname": "Magadum",
  "emailid": "anjana@example.com",
  "password": "test123"
}
```

## Main Project Files

- `main.py` — FastAPI routes and startup behavior
- `database.py` — MySQL connection and simple SQL operations
- `schema.sql` — Database and table creation
- `static/index.html` — Single-page interface
- `static/styles.css` — Layout and responsive styling
- `static/app.js` — Browser API calls and CRUD actions
- `requirements.txt` — Python dependencies

## Password Notice

This is a learning project. Passwords are stored in the `password` column for straightforward demonstration. Do not use this setup for production; hash passwords with a library such as `bcrypt` or `argon2` before using real credentials.

## Troubleshooting

### Access denied for MySQL user

- Check `DB_USER` and `DB_PASSWORD` in `.env`.
- Confirm that the MySQL user can sign in.

### Cannot connect to MySQL

- Confirm MySQL Server is running.
- Confirm that port `3306` is correct.
- Check `DB_HOST` in `.env`.

### Module not found

Activate the virtual environment and run:

```powershell
python -m pip install -r requirements.txt
```

### Port 8000 is already in use

Start on another port:

```powershell
uvicorn main:app --reload --port 8001
```

Then open `http://127.0.0.1:8001`.

### Unknown page URL

Unknown non-API page URLs return the application page instead of a blank 404 response. Unknown `/api/...` URLs return a JSON 404 response.