from fastapi import FastAPI, HTTPException, Depends,Header
from pydantic import BaseModel
from typing import List,Annotated
from sqlalchemy.orm import session
import models
from database import engine,sessionlocal
models.Base.metadata.create_all(bind=engine)
app = FastAPI()

class UserBase(BaseModel):
    name: str
    address:str
    role:str

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()

def verify_admin_role(user_role: str = Header(default="user")):
    if user_role.lower() != "admin":
        raise HTTPException(
            status_code=403, 
            detail="Access Denied: Only Admins can perform this action."
        )
    return user_role        

@app.get("/")
def test_server():
    return {"message":"Server is running and database is connected"}


@app.post("/users/")
def create_user(user: UserBase, db: session= Depends(get_db)):
    db_user = models.User(name=user.name, address=user.address, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user) 
    return db_user

@app.get("/users/")
def read_users(db: session = Depends(get_db)):
    users = db.query(models.User).all() 
    return users

@app.put("/users/{user_id}")
def update_user(user_id: int, user_data: UserBase, db: session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.name = user_data.name
    db_user.address = user_data.address
    db_user.role = user_data.role
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: session = Depends(get_db), role: str = Depends(verify_admin_role)):
    
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(db_user)
    db.commit()
    return {"message": "User deleted successfully"}