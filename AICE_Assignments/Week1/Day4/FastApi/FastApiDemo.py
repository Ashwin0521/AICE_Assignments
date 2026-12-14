# pip install fastapi uvicorn
# run: uvicorn FastApiDemo:app --reload

import importlib.metadata
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Calculation(BaseModel):
    a: int
    b: int
    operation: str


@app.get("/")
def read_root():
    return "Hi, U have started with fast api "


@app.get("/version/{package_name}")
def get_package_version(package_name: str):
    try:
        return importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return "invalid package"


@app.post("/calculate")
def calculate(data: Calculation):
    if data.operation == "+":
        return f"sum is {data.a + data.b}"
    elif data.operation == "-":
        return f"subtracted value is {data.a - data.b}"
    else:
        return "invalid operation"
