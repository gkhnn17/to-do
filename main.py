

from fastapi import FastAPI, Depends, Path, HTTPException, Request
from pydantic import Field, BaseModel
from starlette import status
from fastapi.staticfiles import StaticFiles
from starlette.responses import RedirectResponse

from models import Base, Todo
from database import engine, SessionLocal
from sqlalchemy.orm import Session
from typing import Annotated

from routers.auth import router as auth_router
from routers.todo import router as todo_router

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
@app.get("/")
def read_root(request: Request):
    return RedirectResponse(url  ="/todo", status_code=status.HTTP_302_FOUND)
app.include_router(auth_router)
app.include_router(todo_router)

Base.metadata.create_all(bind=engine)
