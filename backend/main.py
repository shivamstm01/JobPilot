from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routes import router as auth_router
from app.jobs.routes import router as jobs_router
from app.subscriptions.routes import router as billing_router
from app.resume.routes import router as resume_router
from app.analytics.routes import router as analytics_router
from app.database import engine, Base
import app.models as models

app = FastAPI(
    title="JobPilot AI Gateway",
    description="API Gateway for JobPilot AI SaaS Platform",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to frontend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database table creation on startup
@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)

# Include Routers
app.include_router(auth_router)
app.include_router(jobs_router)
app.include_router(billing_router)
app.include_router(resume_router)
app.include_router(analytics_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to JobPilot AI Gateway"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# ATS Endpoint
@app.post("/ats/evaluate")
def evaluate_ats(resume: str, jd: str):
    from app.ats.service import HybridATSEngine
    engine = HybridATSEngine()
    return engine.evaluate(resume, jd)

# Manual Job Sync API
@app.post("/jobs/sync")
def sync_jobs():
    from app.scrapers.job_spiders import UnifiedJobScraper
    scraper = UnifiedJobScraper()
    new_jobs = scraper.run_all()
    # In real application, save to DB:
    # save_to_database(new_jobs)
    return {
        "status": "success",
        "message": "Scrapers executed successfully on-demand.",
        "jobs_synced": len(new_jobs),
        "data": new_jobs
    }
