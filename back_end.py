from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import pyodbc

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# SQL connection
con = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=localhost\SQLEXPRESS;"
    "Database=employee;"
    "Trusted_Connection=yes;"
)

@app.get("/", response_class=HTMLResponse)
def form_page(request: Request):
    return templates.TemplateResponse("front_end.html", {"request": request})

@app.post("/submit_form/")
def submit_form(
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...),
    salary: int = Form(...),
    position: str = Form(...)
):
    cursor = con.cursor()
    cursor.execute("""
        INSERT INTO employees_details (first_name, last_name, email, salary, position)
        VALUES (?, ?, ?, ?, ?)
    """, (first_name, last_name, email, salary, position))
    con.commit()

    # Print for debug
    print("Received:", first_name, last_name, email, salary, position)

    return {
        "message": "Data inserted",
        "data": {
            "first_name": first_name, name="firstname",
            "last_name": last_name, name="lastname",
            "email": email, name="email",
            "salary": salary, name="salary",
            "position": position, name="position"
        }
    }
