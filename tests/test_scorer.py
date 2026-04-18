import pytest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.analyzer.scorer import ResumeScorer


class TestResumeScorer:

    def setup_method(self):
        self.scorer = ResumeScorer()

    def test_score_returns_dict_with_required_keys(self):
        """Result must contain all expected keys."""
        result = self.scorer.score(
            resume_text="Python developer with machine learning and SQL experience.",
            job_input="data scientist",
            input_type="title"
        )
        required_keys = [
            "match_score", "resume_skills", "required_skills",
            "missing_skills", "matched_skills",
            "semantic_score", "skill_score"
        ]
        for key in required_keys:
            assert key in result, f"Missing key: {key}"

    def test_score_is_between_0_and_100(self):
        """Score must always be within valid range."""
        result = self.scorer.score(
            resume_text="Python developer with machine learning experience.",
            job_input="data scientist",
            input_type="title"
        )
        assert 0 <= result["match_score"] <= 100

    def test_high_match_scores_higher_than_low_match(self):
        """A strong resume should score higher than a weak one."""
        strong_resume = """
            Python developer with 5 years of machine learning experience.
            Proficient in scikit-learn, tensorflow, pytorch, pandas, numpy.
            Strong SQL and statistical modeling background.
            Deployed ML models using docker and AWS.
        """
        weak_resume = "I like cooking and gardening. No technical background."

        strong_result = self.scorer.score(strong_resume, "data scientist", "title")
        weak_result = self.scorer.score(weak_resume, "data scientist", "title")

        assert strong_result["match_score"] > weak_result["match_score"]

    def test_missing_skills_not_in_resume_skills(self):
        """Missing skills should not appear in resume skills."""
        result = self.scorer.score(
            resume_text="Python developer with SQL experience.",
            job_input="data scientist",
            input_type="title"
        )
        resume_set = set(result["resume_skills"])
        for skill in result["missing_skills"]:
            assert skill not in resume_set

    def test_empty_input_raises_error(self):
        """Should raise ValueError on empty inputs."""
        with pytest.raises(ValueError):
            self.scorer.score("", "", "title")