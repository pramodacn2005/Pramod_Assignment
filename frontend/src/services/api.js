/**
 * API service for communicating with the backend.
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * Fetch all available candidates.
 */
export const getCandidates = async () => {
  const response = await fetch(`${API_BASE_URL}/api/candidates`);
  if (!response.ok) {
    throw new Error('Failed to fetch candidates');
  }
  const data = await response.json();
  return data.candidates;
};

/**
 * Get sample job description.
 */
export const getSampleJob = async () => {
  const response = await fetch(`${API_BASE_URL}/api/job/sample`);
  if (!response.ok) {
    throw new Error('Failed to fetch sample job');
  }
  const data = await response.json();
  return data.job;
};

/**
 * Match candidates against a job description.
 * @param {Object} job - Job description object
 * @param {string} job.title - Job title
 * @param {string[]} job.required_skills - Required skills
 * @param {string[]} job.nice_to_have - Nice-to-have skills
 * @param {number} job.experience_years - Required years of experience
 * @param {string} job.description - Job description
 */
export const matchCandidates = async (job) => {
  const response = await fetch(`${API_BASE_URL}/api/match`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(job),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to match candidates');
  }

  const data = await response.json();
  return data;
};

/**
 * Match candidates against sample job.
 */
export const matchWithSampleJob = async () => {
  const response = await fetch(`${API_BASE_URL}/api/match/sample`, {
    method: 'POST',
  });

  if (!response.ok) {
    throw new Error('Failed to match with sample job');
  }

  const data = await response.json();
  return data;
};

/**
 * Match candidates against second sample job.
 */
export const matchWithSampleJob2 = async () => {
  const response = await fetch(`${API_BASE_URL}/api/match/sample2`, {
    method: 'POST',
  });

  if (!response.ok) {
    throw new Error('Failed to match with sample job 2');
  }

  const data = await response.json();
  return data;
};

