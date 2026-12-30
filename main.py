from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr

from database import (
    create_customer,
    delete_customer,
    get_all_customers,
    get_customer,
    initialize_database,
    update_customer,
)


app = FastAPI(title="Customer CRUD API")
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class UserInput(BaseModel):
    firstname: str
    lastname: str
    emailid: EmailStr
    password: str


class UserUpdate(BaseModel):
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    emailid: Optional[EmailStr] = None
    password: Optional[str] = None


@app.on_event("startup")
def startup() -> None:
    initialize_database()


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/api/customers")
def list_customers(request: Request):
    accept_header = request.headers.get("accept", "")
    if "text/html" in accept_header:
        return FileResponse(STATIC_DIR / "index.html")
    return get_all_customers()


@app.get("/api/customers/{customer_id}")
def read_customer(customer_id: int) -> dict:
    customer = get_customer(customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@app.post("/api/customers", status_code=201)
def add_customer(customer: UserInput) -> dict:
    try:
        return create_customer(
            customer.firstname.strip(),
            customer.lastname.strip(),
            str(customer.emailid).strip(),
            customer.password,
        )
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error


@app.put("/api/customers/{customer_id}")
def edit_customer(customer_id: int, customer: UserUpdate) -> dict:
    existing = get_customer(customer_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    values = customer.model_dump(exclude_unset=True)
    if not values:
        raise HTTPException(status_code=400, detail="At least one field is required")

    try:
        updated = update_customer(
            customer_id,
            firstname=values.get("firstname"),
            lastname=values.get("lastname"),
            emailid=str(values["emailid"]).strip() if "emailid" in values else None,
            password=values.get("password"),
        )
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error

    if updated is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return updated


@app.delete("/api/customers/{customer_id}")
def remove_customer(customer_id: int) -> dict:
    deleted = delete_customer(customer_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.exception_handler(404)
async def not_found(request: Request, exc) -> JSONResponse:
    if request.url.path.startswith("/api/"):
        return JSONResponse(status_code=404, content={"detail": "API route not found"})

    return FileResponse(STATIC_DIR / "index.html")
