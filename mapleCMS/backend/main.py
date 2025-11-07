from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

# ✅ Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# ✅ Dependency for getting the DB session
def get_db():
    db = database.SessionLocal()
    try:
        yield db   # ← FIXED: remove the dash you had (-)
    finally:
        db.close()

# ✅ Root route
@app.get("/")
def read_root():
    return {"message": "Welcome to MapleCMS Backend!"}

# ✅ Create new user route
@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)
