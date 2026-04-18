import re
import logging
from app.analyzer.job_skills_db import (
    SKILLS_TAXONOMY,
    SKILL_ALIASES,
    get_skills_for_job_title,
    get_all_skills_flat
)

logger = logging.getLogger(__name__)


class SkillExtractor:
    """
    Extracts skills from resume text or job description text.
    Uses taxonomy matching with alias resolution for accuracy.
    """

    def __init__(self):
        self.all_skills = get_all_skills_flat()

    def extract_from_text(self, text: str) -> list:
        """
        Extracts skills from any text (resume or job description).

        Args:
            text: Clean text string

        Returns:
            Sorted list of unique skills found
        """
        if not text:
            return []

        text_lower = text.lower()
        text_lower = self._resolve_aliases(text_lower)
        found_skills = self._match_taxonomy(text_lower)
        unique_skills = sorted(list(set(found_skills)))

        logger.info(f"Extracted {len(unique_skills)} skills from text.")
        return unique_skills

    def extract_from_job_title(self, job_title: str) -> list:
        """
        Returns expected skills for a given job title.

        Args:
            job_title: Job title string from user

        Returns:
            List of expected skills
        """
        skills = get_skills_for_job_title(job_title)

        if not skills:
            logger.warning(f"No skills mapping found for job title: '{job_title}'")

        return skills

    def get_missing_skills(self, resume_skills: list, required_skills: list) -> list:
        """
        Computes skills in required_skills that are absent from resume_skills.

        Args:
            resume_skills: Skills found in the resume
            required_skills: Skills required for the job

        Returns:
            List of missing skills
        """
        resume_set = set(s.lower() for s in resume_skills)
        missing = [
            skill for skill in required_skills
            if skill.lower() not in resume_set
        ]
        return sorted(missing)

    def _resolve_aliases(self, text: str) -> str:
        """Replaces known aliases with canonical skill names."""
        for alias, canonical in SKILL_ALIASES.items():
            text = re.sub(rf'\b{re.escape(alias)}\b', canonical, text)
        return text

    def _match_taxonomy(self, text: str) -> list:
        """
        Matches skills from taxonomy against text.
        Handles multi-word skills (e.g. 'machine learning') correctly.
        """
        found = []
        for skill in self.all_skills:
            if ' ' in skill:
                if skill in text:
                    found.append(skill)
            else:
                pattern = rf'\b{re.escape(skill)}\b'
                if re.search(pattern, text):
                    found.append(skill)
        return found