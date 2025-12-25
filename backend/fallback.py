"""
Rule-based matching and explanation system.
Provides deterministic, rule-based logic for skill matching and explanations.
"""

# Predefined skill normalization map
SKILL_NORMALIZATION_MAP = {
    # Frontend frameworks
    "react": ["react", "reactjs", "react.js"],
    "vue": ["vue", "vuejs", "vue.js"],
    "angular": ["angular", "angularjs", "angular.js"],
    "frontend": ["frontend", "front-end", "front end", "ui", "user interface"],
    
    # Languages
    "javascript": ["javascript", "js", "ecmascript"],
    "typescript": ["typescript", "ts"],
    "python": ["python", "py"],
    "java": ["java"],
    
    # Backend
    "node.js": ["node", "nodejs", "node.js"],
    "express": ["express", "expressjs", "express.js"],
    "django": ["django"],
    "spring boot": ["spring", "springboot", "spring boot"],
    
    # Databases
    "mongodb": ["mongodb", "mongo"],
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    
    # Cloud/DevOps
    "aws": ["aws", "amazon web services"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    
    # Other
    "graphql": ["graphql"],
    "redux": ["redux"],
    "html": ["html", "html5"],
    "css": ["css", "css3"],
}


def normalize_skill(skill: str) -> str:
    """
    Normalize a skill name using predefined mapping.
    
    Args:
        skill: Raw skill name from candidate/job
        
    Returns:
        Normalized skill name (lowercase, canonical form)
    """
    skill_lower = skill.lower().strip()
    
    # Direct match
    if skill_lower in SKILL_NORMALIZATION_MAP:
        return skill_lower
    
    # Check if skill matches any variant
    for canonical, variants in SKILL_NORMALIZATION_MAP.items():
        if skill_lower in variants or skill_lower == canonical:
            return canonical
    
    # Return normalized version (lowercase, trimmed)
    return skill_lower


def get_project_relevance_score(project: dict, required_skills: list, nice_to_have: list) -> float:
    """
    Calculate project relevance using rule-based logic.
    
    Args:
        project: Project dictionary with title, description, technologies
        required_skills: List of required skills
        nice_to_have: List of nice-to-have skills
        
    Returns:
        Relevance score between 0.0 and 1.0
    """
    project_text = f"{project.get('title', '')} {project.get('description', '')}".lower()
    project_tech = [tech.lower() for tech in project.get('technologies', [])]
    
    required_matches = 0
    nice_to_have_matches = 0
    
    # Check required skills
    for skill in required_skills:
        skill_normalized = normalize_skill(skill)
        if (skill_normalized in project_text or 
            any(normalize_skill(tech) == skill_normalized for tech in project_tech)):
            required_matches += 1
    
    # Check nice-to-have skills
    for skill in nice_to_have:
        skill_normalized = normalize_skill(skill)
        if (skill_normalized in project_text or 
            any(normalize_skill(tech) == skill_normalized for tech in project_tech)):
            nice_to_have_matches += 1
    
    # Calculate score: 70% weight on required, 30% on nice-to-have
    required_score = required_matches / len(required_skills) if required_skills else 0
    nice_to_have_score = nice_to_have_matches / len(nice_to_have) if nice_to_have else 0
    
    return (required_score * 0.7) + (nice_to_have_score * 0.3)


def generate_template_explanation(candidate_name: str, score: float, 
                                  matched_skills: list, missing_skills: list,
                                  experience_match: bool) -> str:
    """
    Generate a human-readable explanation using templates.
    
    Args:
        candidate_name: Name of the candidate
        score: Overall match score
        matched_skills: List of matched skills
        missing_skills: List of missing required skills
        experience_match: Whether experience requirement is met
        
    Returns:
        Explanation string in natural sentence form
    """
    # Start with candidate name and match score
    explanation = f"{candidate_name} has a match score of {score:.1f}%."
    
    # Add matched skills information
    if matched_skills:
        if len(matched_skills) == 1:
            explanation += f" The candidate possesses the required skill: {matched_skills[0]}."
        else:
            skills_list = ", ".join(matched_skills[:-1]) + f", and {matched_skills[-1]}"
            explanation += f" The candidate possesses {len(matched_skills)} matched skills: {skills_list}."
    else:
        explanation += " The candidate does not have any matched skills."
    
    # Add missing skills information
    if missing_skills:
        if len(missing_skills) == 1:
            explanation += f" However, the candidate is missing the required skill: {missing_skills[0]}."
        else:
            skills_list = ", ".join(missing_skills[:-1]) + f", and {missing_skills[-1]}"
            explanation += f" However, the candidate is missing {len(missing_skills)} required skills: {skills_list}."
    
    # Add experience requirement information
    if experience_match:
        explanation += " The candidate meets the experience requirement."
    else:
        explanation += " The candidate does not meet the experience requirement."
    
    return explanation

