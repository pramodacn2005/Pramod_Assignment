"""
In-memory sample data for candidates and jobs.
"""

CANDIDATES = [
    {
        "id": 1,
        "name": "Alice Johnson",
        "skills": ["React", "JavaScript", "TypeScript", "Node.js", "Python"],
        "experience_years": 3,
        "projects": [
            {
                "title": "E-commerce Platform",
                "description": "Built a full-stack e-commerce platform using React and Node.js with payment integration",
                "technologies": ["React", "Node.js", "MongoDB"]
            },
            {
                "title": "Task Management App",
                "description": "Developed a collaborative task management application with real-time updates",
                "technologies": ["React", "TypeScript", "WebSocket"]
            }
        ]
    },
    {
        "id": 2,
        "name": "Bob Smith",
        "skills": ["Vue.js", "JavaScript", "CSS", "HTML", "Django"],
        "experience_years": 2,
        "projects": [
            {
                "title": "Social Media Dashboard",
                "description": "Created a dashboard for social media analytics with Vue.js frontend",
                "technologies": ["Vue.js", "Django", "PostgreSQL"]
            }
        ]
    },
    {
        "id": 3,
        "name": "Carol Williams",
        "skills": ["React", "Redux", "TypeScript", "Express", "MongoDB", "AWS"],
        "experience_years": 5,
        "projects": [
            {
                "title": "Cloud Infrastructure Tool",
                "description": "Designed and implemented a cloud infrastructure management tool",
                "technologies": ["React", "TypeScript", "AWS", "Docker"]
            },
            {
                "title": "Microservices Architecture",
                "description": "Led development of a microservices-based application with React frontend",
                "technologies": ["React", "Node.js", "Docker", "Kubernetes"]
            }
        ]
    },
    {
        "id": 4,
        "name": "David Brown",
        "skills": ["Angular", "TypeScript", "Java", "Spring Boot"],
        "experience_years": 4,
        "projects": [
            {
                "title": "Enterprise Application",
                "description": "Developed enterprise-level application with Angular and Spring Boot",
                "technologies": ["Angular", "Java", "Spring Boot", "MySQL"]
            }
        ]
    },
    {
        "id": 5,
        "name": "Eva Martinez",
        "skills": ["React", "Next.js", "TypeScript", "GraphQL", "PostgreSQL"],
        "experience_years": 2,
        "projects": [
            {
                "title": "Blog Platform",
                "description": "Built a modern blog platform with Next.js and GraphQL",
                "technologies": ["Next.js", "React", "GraphQL", "PostgreSQL"]
            }
        ]
    }
]

SAMPLE_JOB = {
    "title": "Senior Frontend Developer",
    "required_skills": ["React", "TypeScript", "JavaScript"],
    "nice_to_have": ["Node.js", "AWS", "Docker"],
    "experience_years": 3,
    "description": "We are looking for an experienced frontend developer with strong React skills and TypeScript expertise."
}

SAMPLE_JOB_2 = {
    "title": "Full-Stack Developer",
    "required_skills": ["JavaScript", "Node.js", "Python"],
    "nice_to_have": ["React", "MongoDB", "AWS"],
    "experience_years": 2,
    "description": "We need a full-stack developer proficient in JavaScript and Node.js, with Python experience preferred."
}



