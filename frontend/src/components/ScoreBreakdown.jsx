import './ScoreBreakdown.css';

/**
 * ScoreBreakdown component for displaying detailed score information.
 */
export default function ScoreBreakdown({ candidate }) {
  return (
    <div className="score-breakdown">
      <div className="breakdown-header">
        <h4>Score Breakdown</h4>
      </div>
      
      <div className="breakdown-scores">
        <div className="score-item">
          <span className="score-label">Skills</span>
          <span className="score-value">{candidate.skill_score.toFixed(1)}%</span>
        </div>
        <div className="score-item">
          <span className="score-label">Experience</span>
          <span className="score-value">{candidate.experience_score.toFixed(1)}%</span>
        </div>
        <div className="score-item">
          <span className="score-label">Projects</span>
          <span className="score-value">{candidate.project_score.toFixed(1)}%</span>
        </div>
      </div>

      {candidate.matched_skills && candidate.matched_skills.length > 0 && (
        <div className="skills-section">
          <div className="skills-matched">
            <strong>Matched Skills:</strong>
            <div className="skills-tags">
              {candidate.matched_skills.map((skill, idx) => (
                <span key={idx} className="skill-tag matched">
                  {skill}
                </span>
              ))}
            </div>
          </div>
        </div>
      )}

      {candidate.missing_skills && candidate.missing_skills.length > 0 && (
        <div className="skills-section">
          <div className="skills-missing">
            <strong>Missing Skills:</strong>
            <div className="skills-tags">
              {candidate.missing_skills.map((skill, idx) => (
                <span key={idx} className="skill-tag missing">
                  {skill}
                </span>
              ))}
            </div>
          </div>
        </div>
      )}

      {candidate.explanation && (
        <div className="explanation-section">
          <strong>Explanation:</strong>
          <div 
            className="explanation-text"
            style={{
              padding: '16px',
              borderRadius: '8px',
              background: candidate.explanation.includes('AI-GENERATED') 
                ? 'linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(5, 150, 105, 0.1) 100%)'
                : 'linear-gradient(135deg, rgba(107, 114, 128, 0.1) 0%, rgba(75, 85, 99, 0.1) 100%)',
              border: `2px solid ${candidate.explanation.includes('AI-GENERATED') 
                ? 'rgba(16, 185, 129, 0.3)' 
                : 'rgba(107, 114, 128, 0.3)'}`,
              whiteSpace: 'pre-line',
              fontFamily: candidate.explanation.includes('AI-GENERATED') 
                ? 'inherit' 
                : 'monospace',
              fontSize: candidate.explanation.includes('AI-GENERATED') 
                ? '15px' 
                : '13px',
            }}
          >
            {candidate.explanation}
          </div>
        </div>
      )}
    </div>
  );
}

