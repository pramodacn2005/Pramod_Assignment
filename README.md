# Candidate Matcher

A full-stack candidate-job matching system that demonstrates backend reasoning and modern frontend UI/UX.

## Project Overview

Candidate Matcher is a production-minded candidate matching system that combines:
- **Rule-based scoring engine** for deterministic ranking
- **Rule-based skill matching** using normalization and text matching
- **Modern React frontend** with clean, intuitive UI

## Architecture

### Backend (FastAPI)
- `main.py` - FastAPI entry point with REST endpoints
- `scorer.py` - Rule-based scoring engine (deterministic ranking)
- `fallback.py` - Rule-based skill matching and explanation generation
- `data.py` - In-memory sample data

### Frontend (React + Vite)
- `Dashboard.jsx` - Main application view
- `JobForm.jsx` - Job requirements input form
- `CandidateCard.jsx` - Candidate display with match scores
- `ScoreBreakdown.jsx` - Detailed score breakdown component
- `api.js` - API service layer

## Key Features

1. **Deterministic Scoring**: Rule-based logic ensures consistent, explainable rankings
2. **Rule-based Matching**: Skill matching using normalization and text analysis
3. **Clean UI/UX**: Modern, responsive interface with clear visual hierarchy
4. **Score Transparency**: Detailed breakdowns show how scores are calculated

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the server:
```bash
python main.py
# Or: uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The app will be available at `http://localhost:5173`

## API Endpoints

- `GET /` - Health check
- `GET /api/candidates` - Get all candidates
- `GET /api/job/sample` - Get sample job 1
- `GET /api/job/sample2` - Get sample job 2
- `POST /api/match` - Match candidates against a job
- `POST /api/match/sample` - Match with sample job 1
- `POST /api/match/sample2` - Match with sample job 2

## Scoring Algorithm

The matching system uses a weighted scoring approach:

- **Skills (50%)**: Matches required and nice-to-have skills using normalization and text matching
- **Experience (30%)**: Evaluates years of experience with partial credit
- **Projects (20%)**: Analyzes project relevance to job requirements using rule-based text matching

Final scores are deterministic and rankable, ensuring consistent results.

## Matching Logic

The system uses rule-based logic for all matching:
- **Skill Normalization**: Predefined mappings handle variations (e.g., "React" = "ReactJS" = "React.js")
- **Text Matching**: Project descriptions and technologies are matched against required skills
- **Template Explanations**: Human-readable explanations generated from match results

All matching is deterministic and does not rely on external AI services.



## Engineering Principles

- **Separation of Concerns**: Clear boundaries between scoring, matching, and explanation logic
- **Deterministic Ranking**: Rule-based scoring ensures reproducible results
- **Code Clarity**: Readable, explainable code suitable for interviews
- **Production-Minded**: Error handling, validation, and proper structure

## License

This project is created for demonstration purposes.

