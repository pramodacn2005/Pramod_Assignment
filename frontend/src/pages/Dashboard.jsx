import { useState } from 'react';
import JobForm from '../components/JobForm';
import CandidateCard from '../components/CandidateCard';
import { matchCandidates, matchWithSampleJob, matchWithSampleJob2 } from '../services/api';
import './Dashboard.css';

/**
 * Dashboard page - main view for the candidate matching system.
 */
export default function Dashboard() {
  const [candidates, setCandidates] = useState([]);
  const [currentJob, setCurrentJob] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleJobSubmit = async (jobData) => {
    setIsLoading(true);
    setError(null);
    
    try {
      const result = await matchCandidates(jobData);
      setCandidates(result.candidates);
      setCurrentJob(result.job);
    } catch (err) {
      setError(err.message || 'Failed to match candidates');
      console.error('Error matching candidates:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleLoadSample = async () => {
    setIsLoading(true);
    setError(null);
    
    try {
      const result = await matchWithSampleJob();
      setCandidates(result.candidates);
      setCurrentJob(result.job);
    } catch (err) {
      setError(err.message || 'Failed to load sample job');
      console.error('Error loading sample job:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleLoadSample2 = async () => {
    setIsLoading(true);
    setError(null);
    
    try {
      const result = await matchWithSampleJob2();
      setCandidates(result.candidates);
      setCurrentJob(result.job);
    } catch (err) {
      setError(err.message || 'Failed to load sample job 2');
      console.error('Error loading sample job 2:', err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div>
          <h1>Candidate Matcher</h1>
          <p className="subtitle">Intelligent Job Matching System</p>
        </div>
      </header>

      <main className="dashboard-content">
        <JobForm
          onSubmit={handleJobSubmit}
          onLoadSample={handleLoadSample}
          onLoadSample2={handleLoadSample2}
          isLoading={isLoading}
        />

        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        {currentJob && (
          <div className="current-job-info">
            <h2 style={{ margin: 0, marginBottom: '16px' }}>Matching Results for: {currentJob.title}</h2>
            <div className="job-requirements">
              <div>
                <strong>Required Skills:</strong>{' '}
                {currentJob.required_skills.join(', ')}
              </div>
              {currentJob.nice_to_have && currentJob.nice_to_have.length > 0 && (
                <div>
                  <strong>Nice-to-Have:</strong>{' '}
                  {currentJob.nice_to_have.join(', ')}
                </div>
              )}
              {currentJob.experience_years > 0 && (
                <div>
                  <strong>Experience Required:</strong> {currentJob.experience_years} years
                </div>
              )}
            </div>
          </div>
        )}

        {candidates.length > 0 && (
          <div className="candidates-section">
            <h2>
              Matched Candidates ({candidates.length})
            </h2>
            <div className="candidates-list">
              {candidates.map((candidate, index) => (
                <CandidateCard
                  key={candidate.id}
                  candidate={candidate}
                  rank={index + 1}
                />
              ))}
            </div>
          </div>
        )}

        {!isLoading && candidates.length === 0 && !currentJob && (
          <div className="empty-state">
            <p>Enter job requirements above to start matching candidates.</p>
            <p className="hint">Or click "Load Sample Job" to see an example.</p>
          </div>
        )}
      </main>
    </div>
  );
}

