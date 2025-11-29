from fastapi import FastAPI, Depends, HTTPException
from app.database import engine, SessionLocal, Base
from typing import Annotated
from sqlalchemy.orm import Session
from app.auth import router, get_current_user

app = FastAPI()
app.include_router(router)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


@app.get("/")
async def user(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail="Authentication failed")
    return {"User": user}