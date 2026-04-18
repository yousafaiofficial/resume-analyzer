import logging
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.analyzer.skill_extractor import SkillExtractor

logger = logging.getLogger(__name__)


# Rich job title descriptions for better semantic matching
JOB_TITLE_DESCRIPTIONS = {
    "data scientist": """
        Data scientist with expertise in Python, machine learning, deep learning,
        statistical modeling, data analysis, pandas, numpy, scikit-learn, tensorflow,
        pytorch, SQL, data visualization, feature engineering, hypothesis testing,
        predictive modeling, regression, classification, clustering, git, aws.
    """,
    "machine learning engineer": """
        Machine learning engineer skilled in Python, ML model development, deep learning,
        tensorflow, pytorch, mlops, docker, kubernetes, REST API, model deployment,
        feature engineering, scikit-learn, SQL, git, cloud, aws, ci/cd pipelines,
        data pipelines, model optimization, production ML systems.
    """,
    "data engineer": """
        Data engineer with skills in Python, SQL, Apache Spark, Hadoop, Kafka, Airflow,
        ETL pipelines, data warehousing, AWS, Docker, PostgreSQL, data modeling,
        Scala, git, Linux, Databricks, BigQuery, Snowflake, data infrastructure.
    """,
    "data analyst": """
        Data analyst proficient in SQL, Python, Excel, Tableau, Power BI, statistics,
        data visualization, pandas, numpy, business intelligence, reporting, dashboards,
        communication, Google Analytics, data cleaning, analytical thinking.
    """,
    "software engineer": """
        Software engineer with knowledge of Python, Java, JavaScript, git, Docker,
        REST API, SQL, Linux, agile methodology, ci/cd, data structures, algorithms,
        system design, code review, unit testing, microservices.
    """,
    "backend engineer": """
        Backend engineer experienced in Python, Java, SQL, REST API design, Docker,
        PostgreSQL, Redis, AWS, git, Linux, Flask, Django, FastAPI,
        microservices architecture, ci/cd, database optimization, scalability.
    """,
    "nlp engineer": """
        NLP engineer with expertise in Python, natural language processing, spacy,
        hugging face, transformers, BERT, pytorch, tensorflow, text classification,
        named entity recognition, machine learning, deep learning, git, model fine-tuning.
    """,
    "ai engineer": """
        AI engineer skilled in Python, machine learning, deep learning, large language models,
        pytorch, tensorflow, hugging face, fine-tuning, REST API, docker,
        mlops, git, aws, generative ai, model deployment, prompt engineering.
    """,
    "devops engineer": """
        DevOps engineer with expertise in Docker, Kubernetes, ci/cd pipelines, Jenkins,
        GitHub Actions, Terraform, Ansible, AWS, Linux, bash scripting,
        monitoring, git, Python, infrastructure as code, cloud deployment.
    """,
    "full stack developer": """
        Full stack developer proficient in JavaScript, TypeScript, React, Node.js, Python,
        SQL, REST API, git, Docker, HTML, CSS, PostgreSQL, MongoDB, AWS,
        responsive design, frontend frameworks, backend development.
    """,
    "graphic designer": """
        Graphic designer with expertise in Adobe Photoshop, Illustrator, CorelDRAW, Canva,
        logo design, brand identity, visual communication, typography, color theory,
        social media design, print media, digital marketing, creative thinking,
        client communication, branding, UI design, layout design, marketing materials.
    """,
    "ui ux designer": """
        UI UX designer skilled in Figma, Adobe XD, user research, wireframing, prototyping,
        visual design, interaction design, usability testing, responsive design,
        design systems, typography, color theory, HTML, CSS, user-centered design.
    """,
    "product manager": """
        Product manager experienced in product strategy, roadmap planning, agile, scrum,
        stakeholder management, user research, data analysis, SQL, communication,
        project management, cross-functional collaboration, product lifecycle, go-to-market.
    """,
    "frontend developer": """
        Frontend developer proficient in JavaScript, TypeScript, React, HTML, CSS,
        responsive design, git, REST API, performance optimization, cross-browser compatibility,
        UI components, state management, testing, webpack, accessibility.
    """
}


def enrich_job_title(job_title: str, skills: list) -> str:
    """
    Converts a job title into rich descriptive text for better TF-IDF matching.
    Falls back to skills list or raw title if no description exists.
    """
    title_clean = job_title.lower().strip()

    # Try exact match first
    if title_clean in JOB_TITLE_DESCRIPTIONS:
        return JOB_TITLE_DESCRIPTIONS[title_clean]

    # Try partial match
    for key, desc in JOB_TITLE_DESCRIPTIONS.items():
        if key in title_clean or title_clean in key:
            return desc

    # Fall back: build description from skills + title words
    if skills:
        skill_text = ", ".join(skills)
        return f"{job_title} professional with skills in {skill_text}"

    # Last resort: just use the title repeated with context
    return f"Professional {job_title} role requiring {job_title} expertise and skills"


class ResumeScorer:
    """
    Scores resume-to-job match using a hybrid approach:
    - TF-IDF semantic similarity (60%)
    - Skill overlap ratio (40%)
    """

    def __init__(self):
        self.extractor = SkillExtractor()
        self.vectorizer = TfidfVectorizer(
            stop_words='english',
            ngram_range=(1, 2),
            max_features=5000
        )
        logger.info("ResumeScorer initialized with TF-IDF engine.")

    def score(self, resume_text: str, job_input: str, input_type: str = "description") -> dict:
        """
        Main scoring method.

        Args:
            resume_text:  Clean text extracted from resume PDF
            job_input:    Either a job description (text) or job title (string)
            input_type:   'description' or 'title'

        Returns:
            Dictionary with match_score, skills analysis
        """
        if not resume_text or not job_input:
            raise ValueError("Resume text and job input cannot be empty.")

        # Step 1 — Extract skills from resume
        resume_skills = self.extractor.extract_from_text(resume_text)

        # Step 2 — Get required skills + build job text
        if input_type == "title":
            required_skills = self.extractor.extract_from_job_title(job_input)
            # Use rich description instead of bare skills list
            job_text = enrich_job_title(job_input, required_skills)
        else:
            required_skills = self.extractor.extract_from_text(job_input)
            job_text = job_input

        # Step 3 — Compute TF-IDF semantic similarity
        semantic_score = self._compute_tfidf_similarity(resume_text, job_text)

        # Step 4 — Compute skill overlap score
        skill_score = self._compute_skill_overlap(resume_skills, required_skills)

        # Step 5 — Compute final hybrid score
        final_score = self._compute_final_score(semantic_score, skill_score)

        # Step 6 — Get missing and matched skills
        missing_skills = self.extractor.get_missing_skills(resume_skills, required_skills)
        matched_skills = [s for s in required_skills if s in resume_skills]

        result = {
            "match_score":    final_score,
            "resume_skills":  resume_skills,
            "required_skills": required_skills,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "semantic_score": round(semantic_score * 100, 2),
            "skill_score":    round(skill_score * 100, 2)
        }

        logger.info(f"Scoring complete. Final score: {final_score}%")
        return result

    def _compute_tfidf_similarity(self, text1: str, text2: str) -> float:
        """
        Computes cosine similarity between two texts using TF-IDF vectors.
        Returns value between 0.0 and 1.0.
        """
        if not text1.strip() or not text2.strip():
            return 0.0

        text1 = text1[:5000]
        text2 = text2[:5000]

        try:
            tfidf_matrix = self.vectorizer.fit_transform([text1, text2])
            similarity   = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]
            return float(np.clip(similarity, 0.0, 1.0))
        except Exception as e:
            logger.warning(f"TF-IDF similarity failed: {e}")
            return 0.0

    def _compute_skill_overlap(self, resume_skills: list, required_skills: list) -> float:
        """
        Computes fraction of required skills present in resume.
        Returns value between 0.0 and 1.0.
        """
        if not required_skills:
            return 0.0

        resume_set = set(s.lower() for s in resume_skills)
        matched    = sum(1 for s in required_skills if s.lower() in resume_set)
        return matched / len(required_skills)

    def _compute_final_score(self, semantic_score: float, skill_score: float) -> int:
        """
        Combines scores into final percentage.
        Weights: 60% semantic, 40% skill overlap.
        """
        raw   = (semantic_score * 0.60) + (skill_score * 0.40)
        final = round(raw * 100)
        return int(np.clip(final, 0, 100))