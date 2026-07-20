from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
from crud import router as second_router

app = FastAPI()

app.include_router(second_router)

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    roll : int

@app.post("/create/")
def create_student(student: Student): 
    return {"message": f"Student {student.name} with roll number {student.roll} has been created."}


@app.get("/")
def read_root():
    return {"message": "Hello, World!!!!!"}


@app.get("/greet/")
def read_item(name: str, age: Optional[int] = None):
    return {"message": f"Hello, {name}! You are {age} years old." if age else f"Hello, {name}!"}
