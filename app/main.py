from fastapi import FastAPI
from app.db import create_db_and_tables
from app.routes import students, groups

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(students.router)
app.include_router(groups.router)