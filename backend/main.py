"""
FastAPI entry point for the Candidate Matcher candidate-job matching system.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from scorer import rank_candidates
from data import CANDIDATES, SAMPLE_JOB, SAMPLE_JOB_2

app = FastAPI(
    title="Candidate Matcher API",
    description="Candidate-Job Matching System",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class SkillRequirement(BaseModel):
    required_skills: List[str]
    nice_to_have: List[str] = []


class JobDescription(BaseModel):
    title: str
    required_skills: List[str]
    nice_to_have: List[str] = []
    experience_years: int = 0
    description: Optional[str] = None


class CandidateResponse(BaseModel):
    id: int
    name: str
    skills: List[str]
    experience_years: int
    projects: List[dict]
    total_score: float
    skill_score: float
    experience_score: float
    project_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    explanation: str


class MatchResponse(BaseModel):
    candidates: List[CandidateResponse]
    job: dict


@app.get("/")
def root():
    """Health check endpoint."""
    return {"message": "Candidate Matcher API is running", "version": "1.0.0"}


@app.get("/api/candidates")
def get_candidates():
    """Get all available candidates."""
    return {"candidates": CANDIDATES}


@app.get("/api/job/sample")
def get_sample_job():
    """Get first sample job description."""
    return {"job": SAMPLE_JOB}


@app.get("/api/job/sample2")
def get_sample_job_2():
    """Get second sample job description."""
    return {"job": SAMPLE_JOB_2}


@app.post("/api/match", response_model=MatchResponse)
def match_candidates(job: JobDescription):
    """
    Match candidates against a job description.
    Returns ranked list of candidates with scores.
    """
    if not job.required_skills:
        raise HTTPException(
            status_code=400,
            detail="At least one required skill must be provided"
        )
    
    try:
        job_dict = job.dict()
        ranked = rank_candidates(CANDIDATES, job_dict)
        
        return {
            "candidates": ranked,
            "job": job_dict
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error matching candidates: {str(e)}"
        )


@app.post("/api/match/sample")
def match_with_sample_job():
    """Match candidates against the first sample job."""
    ranked = rank_candidates(CANDIDATES, SAMPLE_JOB)
    
    return {
        "candidates": ranked,
        "job": SAMPLE_JOB
    }


@app.post("/api/match/sample2")
def match_with_sample_job_2():
    """Match candidates against the second sample job."""
    ranked = rank_candidates(CANDIDATES, SAMPLE_JOB_2)
    
    return {
        "candidates": ranked,
        "job": SAMPLE_JOB_2
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

