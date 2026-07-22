from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from ..database import get_db
from ..models import Job

router = APIRouter(prefix="/jobs", tags=["jobs"])

class JobCreate(BaseModel):
    tenant_id: int
    title: str
    description: str
    location: str
    job_type: str # Remote, Hybrid, On-site
    salary_range: Optional[str] = None

class JobResponse(BaseModel):
    id: int
    tenant_id: int
    title: str
    description: str
    location: str
    job_type: str
    salary_range: Optional[str] = None
    is_active: bool

    class Config:
        orm_mode = True

@router.post("/", response_model=JobResponse)
def create_job(job_in: JobCreate, db: Session = Depends(get_db)):
    new_job = Job(
        tenant_id=job_in.tenant_id,
        title=job_in.title,
        description=job_in.description,
        location=job_in.location,
        job_type=job_in.job_type,
        salary_range=job_in.salary_range
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return new_job

@router.get("/", response_model=List[JobResponse])
def get_jobs(tenant_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(Job)
    if tenant_id:
        # Multi-tenancy filtering
        query = query.filter(Job.tenant_id == tenant_id)
    return query.all()
