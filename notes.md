# Development Notes

## Scoring Algorithm

- **Skills (50%)**: 70% weight on required, 30% on nice-to-have
- **Experience (30%)**: Full credit if met, partial credit if close
- **Projects (20%)**: Average relevance across all projects
- **Total**: Weighted sum, deterministic ranking

## Skill Matching

- Uses normalization map for synonyms (React = ReactJS = React.js)
- Exact matching after normalization
- No external dependencies required

## Key Components

**Backend:**
- `scorer.py` - Core ranking algorithm
- `fallback.py` - Skill normalization and explanations
- `main.py` - FastAPI endpoints
- `data.py` - Sample data

**Frontend:**
- `Dashboard.jsx` - Main view
- `JobForm.jsx` - Job input
- `CandidateCard.jsx` - Candidate display
- `ScoreBreakdown.jsx` - Score details

## Design Decisions

1. **Rule-Based Only**: No AI dependencies, always reliable
2. **Deterministic**: Same input = same output
3. **Simple State**: React hooks, no external libraries
4. **Clean Code**: Clear structure, easy to explain

## Testing

- Two sample jobs for testing different scenarios
- Handles edge cases (empty skills, missing data)
- Error handling and validation throughout



