from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from ..database import get_db
from ..models import User, Tenant
from .security import get_password_hash, verify_password, create_access_token, create_refresh_token

router = APIRouter(prefix="/auth", tags=["auth"])

class UserRegister(BaseModel):
    email: EmailStr
    password: str
    tenant_name: str # Sign up creates a tenant by default (Multi-tenancy Day 1)
    domain: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

@router.post("/register", response_model=dict)
def register(user_in: UserRegister, db: Session = Depends(get_db)):
    # Check if tenant exists
    db_tenant = db.query(Tenant).filter(Tenant.domain == user_in.domain).first()
    if db_tenant:
        raise HTTPException(status_code=400, detail="Tenant domain already registered")

    # Check if user exists
    db_user = db.query(User).filter(User.email == user_in.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create Tenant
    new_tenant = Tenant(name=user_in.tenant_name, domain=user_in.domain)
    db.add(new_tenant)
    db.commit()
    db.refresh(new_tenant)

    # Create Admin User for this Tenant
    hashed_pwd = get_password_hash(user_in.password)
    new_user = User(
        email=user_in.email,
        hashed_password=hashed_pwd,
        role="TENANT_ADMIN",
        tenant_id=new_tenant.id
    )
    db.add(new_user)
    db.commit()
    
    return {"message": "Tenant and Admin User registered successfully"}

@router.post("/login", response_model=Token)
def login(user_in: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )
    
    access_token = create_access_token(subject=user.email)
    refresh_token = create_refresh_token(subject=user.email)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }
