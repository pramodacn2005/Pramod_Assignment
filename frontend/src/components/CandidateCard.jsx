import { useState } from 'react';
import ScoreBreakdown from './ScoreBreakdown';
import './CandidateCard.css';

/**
 * CandidateCard component for displaying candidate information and match score.
 */
export default function CandidateCard({ candidate, rank }) {
  const [isExpanded, setIsExpanded] = useState(false);

  const getScoreColor = (score) => {
    if (score >= 80) return 'linear-gradient(135deg, #10b981 0%, #059669 100%)';
    if (score >= 60) return 'linear-gradient(135deg, #f59e0b 0%, #d97706 100%)';
    return 'linear-gradient(135deg, #ef4444 0%, #dc2626 100%)';
  };

  return (
    <div className="candidate-card">
      <div className="card-header">
        <div className="candidate-info">
          <div className="rank-badge">#{rank}</div>
          <div>
            <h3 className="candidate-name">{candidate.name}</h3>
            <div className="candidate-meta">
              <span>{candidate.experience_years} years experience</span>
              <span className="separator">•</span>
              <span>{candidate.skills.length} skills</span>
            </div>
          </div>
        </div>
        <div
          className="score-badge"
          style={{ background: getScoreColor(candidate.total_score) }}
        >
          {candidate.total_score.toFixed(1)}%
        </div>
      </div>

      <div className="card-body">
        <div className="skills-preview">
          <strong>Skills:</strong>
          <div className="skills-list">
            {candidate.skills.slice(0, 5).map((skill, idx) => (
              <span key={idx} className="skill-chip">
                {skill}
              </span>
            ))}
            {candidate.skills.length > 5 && (
              <span className="skill-chip more">
                +{candidate.skills.length - 5} more
              </span>
            )}
          </div>
        </div>

        {candidate.projects && candidate.projects.length > 0 && (
          <div className="projects-preview">
            <strong>Projects:</strong>
            <ul>
              {candidate.projects.slice(0, 2).map((project, idx) => (
                <li key={idx}>{project.title}</li>
              ))}
              {candidate.projects.length > 2 && (
                <li className="more-projects">
                  +{candidate.projects.length - 2} more projects
                </li>
              )}
            </ul>
          </div>
        )}

        <button
          className="toggle-button"
          onClick={() => setIsExpanded(!isExpanded)}
        >
          {isExpanded ? 'Hide Details' : 'Show Details'}
          <span className="toggle-icon">{isExpanded ? '▲' : '▼'}</span>
        </button>

        {isExpanded && <ScoreBreakdown candidate={candidate} />}
      </div>
    </div>
  );
}

