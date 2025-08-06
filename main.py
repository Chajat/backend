from fastapi import FastAPI, Form, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from db import SessionLocal, engine 
import bcrypt
from sqlalchemy.orm import Mapped, mapped_column 
from sqlalchemy.ext.declarative import as_declarative, declared_attr
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@as_declarative()
class Base:
    id: int
    __name__: str

    @declared_attr
    def __tablename__(cls) -> str:
        return cls.__name__.lower()
Base.metadata.create_all(bind=engine)
class User(Base):
    __tablename__ = 'usuarios'
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column()
    password: Mapped[str] = mapped_column()

@app.get("/")
def health_check():
    return {"status": "healthy"}   
@app.post("/register")
def register(email: str = Form(...), password: str = Form(...)):
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    db = SessionLocal()
    new_user = User(email=email, password=hashed_password.decode('utf-8'))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    db.close()
    return {"message": "User registered successfully", "user_id": new_user.id}     

@app.post("/login")
def login(email: str = Form(...), password: str = Form(...)): 
    return {"message": "Login successful"}  
