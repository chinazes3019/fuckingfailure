from fastapi import FastAPI
from pydantic import BaseModel
import psutil
import random

app = FastAPI()


class Name(BaseModel):
    name: str


@app.get("/api/status")
def status():
    return {"status": "API работает"}


@app.get("/api/pc")
def pc():
    return {
        "cpu": psutil.cpu_percent(),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent
    }

@app.get("/api/random-number")
def random_number():
    return {"number": random.randint(1, 100)}

@app.get("/api/sayhello")
def say_hello(data: Name):
    return {"message": f"Привет, {data.name}"}
