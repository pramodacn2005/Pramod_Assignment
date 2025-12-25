import { useState } from 'react';
import './JobForm.css';

/**
 * JobForm component for inputting job requirements.
 */
export default function JobForm({ onSubmit, onLoadSample, onLoadSample2, isLoading }) {
  const [formData, setFormData] = useState({
    title: '',
    required_skills: '',
    nice_to_have: '',
    experience_years: 0,
    description: '',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: name === 'experience_years' ? parseInt(value) || 0 : value,
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    // Parse skills from comma-separated strings
    const required_skills = formData.required_skills
      .split(',')
      .map((s) => s.trim())
      .filter((s) => s.length > 0);
    
    const nice_to_have = formData.nice_to_have
      .split(',')
      .map((s) => s.trim())
      .filter((s) => s.length > 0);

    if (required_skills.length === 0) {
      alert('Please provide at least one required skill');
      return;
    }

    onSubmit({
      title: formData.title,
      required_skills,
      nice_to_have,
      experience_years: formData.experience_years,
      description: formData.description,
    });
  };

  return (
    <div className="job-form-container">
      <h2>Job Requirements</h2>
      <form onSubmit={handleSubmit} className="job-form">
        <div className="form-group">
          <label htmlFor="title">Job Title</label>
          <input
            type="text"
            id="title"
            name="title"
            value={formData.title}
            onChange={handleChange}
            placeholder="e.g., Senior Frontend Developer"
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="required_skills">
            Required Skills <span className="required">*</span>
          </label>
          <input
            type="text"
            id="required_skills"
            name="required_skills"
            value={formData.required_skills}
            onChange={handleChange}
            placeholder="e.g., React, TypeScript, JavaScript (comma-separated)"
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="nice_to_have">Nice-to-Have Skills</label>
          <input
            type="text"
            id="nice_to_have"
            name="nice_to_have"
            value={formData.nice_to_have}
            onChange={handleChange}
            placeholder="e.g., Node.js, AWS, Docker (comma-separated)"
          />
        </div>

        <div className="form-group">
          <label htmlFor="experience_years">Required Experience (years)</label>
          <input
            type="number"
            id="experience_years"
            name="experience_years"
            value={formData.experience_years}
            onChange={handleChange}
            min="0"
          />
        </div>

        <div className="form-group">
          <label htmlFor="description">Job Description (optional)</label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows="3"
            placeholder="Brief job description..."
          />
        </div>

        <div className="form-actions">
          <button type="submit" disabled={isLoading} className="btn-primary">
            {isLoading ? 'Matching...' : 'Match Candidates'}
          </button>
          <button
            type="button"
            onClick={onLoadSample}
            disabled={isLoading}
            className="btn-secondary"
          >
            Load Sample Job 1
          </button>
          <button
            type="button"
            onClick={onLoadSample2}
            disabled={isLoading}
            className="btn-secondary"
          >
            Load Sample Job 2
          </button>
        </div>
      </form>
    </div>
  );
}



