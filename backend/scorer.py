"""
Rule-based scoring engine for candidate-job matching.
Deterministic logic that does not rely on AI for scoring or ranking.
"""

from typing import List, Dict, Tuple
from fallback import normalize_skill, get_project_relevance_score, generate_template_explanation


def calculate_skill_score(candidate_skills: List[str], 
                         required_skills: List[str],
                         nice_to_have: List[str]) -> Tuple[float, List[str], List[str]]:
    """
    Calculate skill match score using rule-based logic.
    
    Args:
        candidate_skills: List of candidate skills
        required_skills: List of required job skills
        nice_to_have: List of nice-to-have job skills
        
    Returns:
        Tuple of (score, matched_skills, missing_skills)
    """
    matched_required = []
    matched_nice_to_have = []
    missing_required = []
    
    # Normalize all skills
    candidate_normalized = [normalize_skill(skill) for skill in candidate_skills]
    required_normalized = [normalize_skill(skill) for skill in required_skills]
    nice_to_have_normalized = [normalize_skill(skill) for skill in nice_to_have]
    
    # Check required skills using normalization
    for req_skill in required_skills:
        req_norm = normalize_skill(req_skill)
        
        # Check normalized exact match
        if req_norm in candidate_normalized:
            matched_required.append(req_skill)
        else:
            missing_required.append(req_skill)
    
    # Check nice-to-have skills
    for nice_skill in nice_to_have:
        nice_norm = normalize_skill(nice_skill)
        
        if nice_norm in candidate_normalized:
            matched_nice_to_have.append(nice_skill)
    
    # Calculate score: 70% weight on required, 30% on nice-to-have
    required_score = len(matched_required) / len(required_skills) if required_skills else 0.0
    nice_to_have_score = len(matched_nice_to_have) / len(nice_to_have) if nice_to_have else 0.0
    
    # Combined score (required skills are critical)
    skill_score = (required_score * 0.7) + (nice_to_have_score * 0.3)
    
    all_matched = matched_required + matched_nice_to_have
    
    return skill_score * 100, all_matched, missing_required


def calculate_experience_score(candidate_years: int, required_years: int) -> float:
    """
    Calculate experience match score.
    
    Args:
        candidate_years: Candidate's years of experience
        required_years: Required years of experience
        
    Returns:
        Score between 0.0 and 100.0
    """
    if candidate_years >= required_years:
        return 100.0
    
    # Partial credit for partial experience
    if required_years > 0:
        ratio = candidate_years / required_years
        # Cap at 80% for partial match
        return min(80.0, ratio * 100.0)
    
    return 0.0


def calculate_project_score(projects: List[Dict], required_skills: List[str],
                           nice_to_have: List[str]) -> float:
    """
    Calculate project relevance score.
    
    Args:
        projects: List of candidate projects
        required_skills: Required job skills
        nice_to_have: Nice-to-have job skills
        
    Returns:
        Average project relevance score (0.0 to 100.0)
    """
    if not projects:
        return 0.0
    
    project_scores = []
    for project in projects:
        # Use rule-based project relevance analysis
        relevance = get_project_relevance_score(project, required_skills, nice_to_have)
        project_scores.append(relevance * 100)
    
    return sum(project_scores) / len(project_scores) if project_scores else 0.0


def calculate_total_score(candidate: Dict, job: Dict) -> Dict:
    """
    Calculate total match score for a candidate against a job.
    
    Args:
        candidate: Candidate dictionary
        job: Job dictionary
        
    Returns:
        Dictionary with score breakdown and explanation
    """
    # Extract job requirements
    required_skills = job.get("required_skills", [])
    nice_to_have = job.get("nice_to_have", [])
    required_years = job.get("experience_years", 0)
    
    # Extract candidate data
    candidate_skills = candidate.get("skills", [])
    candidate_years = candidate.get("experience_years", 0)
    candidate_projects = candidate.get("projects", [])
    
    # Calculate component scores
    skill_score, matched_skills, missing_skills = calculate_skill_score(
        candidate_skills, required_skills, nice_to_have
    )
    
    experience_score = calculate_experience_score(candidate_years, required_years)
    project_score = calculate_project_score(candidate_projects, required_skills, nice_to_have)
    
    # Weighted total score
    # Skills: 50%, Experience: 30%, Projects: 20%
    total_score = (
        skill_score * 0.5 +
        experience_score * 0.3 +
        project_score * 0.2
    )
    
    # Generate explanation
    experience_match = candidate_years >= required_years
    
    explanation = generate_template_explanation(
        candidate.get("name", "Candidate"),
        total_score,
        matched_skills,
        missing_skills,
        experience_match
    )
    
    return {
        "total_score": round(total_score, 2),
        "skill_score": round(skill_score, 2),
        "experience_score": round(experience_score, 2),
        "project_score": round(project_score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "explanation": explanation
    }


def rank_candidates(candidates: List[Dict], job: Dict) -> List[Dict]:
    """
    Rank candidates by match score (deterministic, rule-based).
    
    Args:
        candidates: List of candidate dictionaries
        job: Job dictionary
        
    Returns:
        List of candidates with scores, sorted by total_score descending
    """
    scored_candidates = []
    
    for candidate in candidates:
        score_data = calculate_total_score(candidate, job)
        scored_candidates.append({
            **candidate,
            **score_data
        })
    
    # Sort by total_score descending
    scored_candidates.sort(key=lambda x: x["total_score"], reverse=True)
    
    return scored_candidates



