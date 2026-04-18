import pytest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.analyzer.skill_extractor import SkillExtractor


class TestSkillExtractor:

    def setup_method(self):
        self.extractor = SkillExtractor()

    def test_extracts_basic_skills(self):
        """Should extract clearly mentioned skills."""
        text = "Experienced in Python, SQL, and machine learning."
        skills = self.extractor.extract_from_text(text)
        assert "python" in skills
        assert "sql" in skills
        assert "machine learning" in skills

    def test_resolves_aliases(self):
        """Should convert 'ml' to 'machine learning'."""
        text = "5 years of ml and dl experience."
        skills = self.extractor.extract_from_text(text)
        assert "machine learning" in skills

    def test_returns_empty_for_blank_text(self):
        """Should return empty list for empty input."""
        skills = self.extractor.extract_from_text("")
        assert skills == []

    def test_missing_skills_detected(self):
        """Should correctly identify missing skills."""
        resume_skills = ["python", "sql"]
        required_skills = ["python", "sql", "docker", "kubernetes"]
        missing = self.extractor.get_missing_skills(resume_skills, required_skills)
        assert "docker" in missing
        assert "kubernetes" in missing
        assert "python" not in missing

    def test_job_title_returns_skills(self):
        """Should return non-empty skills for known job title."""
        skills = self.extractor.extract_from_job_title("data scientist")
        assert len(skills) > 0

    def test_unknown_job_title_returns_empty(self):
        """Should return empty list for unknown job title."""
        skills = self.extractor.extract_from_job_title("underwater basket weaver")
        assert skills == []