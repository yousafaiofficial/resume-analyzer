"""
Job Skills Database
Maps job titles to expected skills and maintains a master skills taxonomy.
Covers major tech roles with realistic skill sets.
"""

# Master skills taxonomy — used for extraction from any text
# Organized by category for maintainability
SKILLS_TAXONOMY = {
    "programming_languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "r",
        "scala", "go", "rust", "kotlin", "swift", "php", "ruby", "matlab",
        "bash", "shell", "perl", "sql", "nosql"
    ],
    "ml_and_ai": [
        "machine learning", "deep learning", "neural networks", "nlp",
        "natural language processing", "computer vision", "reinforcement learning",
        "transfer learning", "feature engineering", "model deployment",
        "model optimization", "a/b testing", "statistical modeling",
        "predictive modeling", "classification", "regression", "clustering",
        "time series", "anomaly detection", "recommendation systems",
        "generative ai", "llm", "large language models", "transformers",
        "bert", "gpt", "fine-tuning"
    ],
    "ml_frameworks": [
        "tensorflow", "pytorch", "keras", "scikit-learn", "xgboost",
        "lightgbm", "catboost", "hugging face", "spacy", "nltk",
        "opencv", "fastai", "jax", "onnx"
    ],
    "data_engineering": [
        "pandas", "numpy", "spark", "hadoop", "kafka", "airflow",
        "dbt", "etl", "data pipeline", "data warehousing", "data modeling",
        "data cleaning", "data wrangling", "feature store", "databricks",
        "snowflake", "redshift", "bigquery", "hive", "pyspark"
    ],
    "databases": [
        "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
        "cassandra", "sqlite", "oracle", "sql server", "dynamodb",
        "firebase", "neo4j", "influxdb"
    ],
    "cloud_and_devops": [
        "aws", "azure", "gcp", "google cloud", "docker", "kubernetes",
        "ci/cd", "jenkins", "github actions", "terraform", "ansible",
        "linux", "unix", "bash scripting", "mlops", "sagemaker",
        "azure ml", "vertex ai", "lambda", "ec2", "s3"
    ],
    "visualization": [
        "matplotlib", "seaborn", "plotly", "tableau", "power bi",
        "looker", "d3.js", "grafana", "kibana"
    ],
    "soft_skills": [
        "communication", "teamwork", "leadership", "problem solving",
        "critical thinking", "project management", "agile", "scrum",
        "collaboration", "presentation", "stakeholder management"
    ],
    "web_and_api": [
        "flask", "django", "fastapi", "rest api", "graphql",
        "html", "css", "react", "node.js", "express", "spring boot"
    ],
    "version_control": [
        "git", "github", "gitlab", "bitbucket", "version control"
    ],
    "statistics": [
        "statistics", "probability", "linear algebra", "calculus",
        "hypothesis testing", "bayesian", "descriptive statistics",
        "inferential statistics", "experimental design"
    ]
}

# Skill aliases — maps shorthand to canonical skill name
SKILL_ALIASES = {
    "ml": "machine learning",
    "dl": "deep learning",
    "ai": "machine learning",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "tf": "tensorflow",
    "sk-learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "hf": "hugging face",
    "gcp": "google cloud",
    "js": "javascript",
    "ts": "typescript",
    "py": "python",
    "postgres": "postgresql",
    "k8s": "kubernetes",
    "git hub": "github",
}

# Job title → expected skills mapping
JOB_SKILLS_MAP = {
    "data scientist": [
        "python", "machine learning", "deep learning", "statistics",
        "pandas", "numpy", "scikit-learn", "sql", "data visualization",
        "feature engineering", "tensorflow", "pytorch", "matplotlib",
        "statistical modeling", "hypothesis testing", "git"
    ],
    "machine learning engineer": [
        "python", "machine learning", "deep learning", "tensorflow",
        "pytorch", "mlops", "docker", "kubernetes", "rest api",
        "feature engineering", "model deployment", "scikit-learn",
        "sql", "git", "cloud", "aws", "python", "ci/cd"
    ],
    "data engineer": [
        "python", "sql", "spark", "hadoop", "kafka", "airflow",
        "etl", "data pipeline", "aws", "docker", "postgresql",
        "data warehousing", "scala", "git", "linux", "databricks"
    ],
    "data analyst": [
        "sql", "python", "excel", "tableau", "power bi",
        "statistics", "data visualization", "pandas", "numpy",
        "communication", "reporting", "google analytics", "git"
    ],
    "software engineer": [
        "python", "java", "javascript", "git", "docker",
        "rest api", "sql", "linux", "agile", "ci/cd",
        "data structures", "algorithms", "system design"
    ],
    "backend engineer": [
        "python", "java", "sql", "rest api", "docker",
        "postgresql", "redis", "aws", "git", "linux",
        "flask", "django", "fastapi", "microservices", "ci/cd"
    ],
    "nlp engineer": [
        "python", "nlp", "natural language processing", "spacy",
        "hugging face", "transformers", "bert", "pytorch",
        "tensorflow", "text classification", "named entity recognition",
        "machine learning", "deep learning", "git"
    ],
    "ai engineer": [
        "python", "machine learning", "deep learning", "llm",
        "large language models", "pytorch", "tensorflow",
        "hugging face", "fine-tuning", "rest api", "docker",
        "mlops", "git", "aws"
    ],
    "devops engineer": [
        "docker", "kubernetes", "ci/cd", "jenkins", "github actions",
        "terraform", "ansible", "aws", "linux", "bash scripting",
        "monitoring", "git", "python"
    ],
    "full stack developer": [
        "javascript", "typescript", "react", "node.js", "python",
        "sql", "rest api", "git", "docker", "html", "css",
        "postgresql", "mongodb", "aws"
    ]
}


def get_skills_for_job_title(job_title: str) -> list:
    """
    Returns expected skills for a given job title.
    Handles partial matches and case insensitivity.

    Args:
        job_title: Raw job title string from user input

    Returns:
        List of expected skills, or empty list if title not found
    """
    job_title_clean = job_title.lower().strip()

    # Exact match first
    if job_title_clean in JOB_SKILLS_MAP:
        return JOB_SKILLS_MAP[job_title_clean]

    # Partial match — e.g. "senior data scientist" → "data scientist"
    for key in JOB_SKILLS_MAP:
        if key in job_title_clean or job_title_clean in key:
            return JOB_SKILLS_MAP[key]

    # No match found
    return []


def get_all_skills_flat() -> list:
    """Returns a flat list of all skills in the taxonomy."""
    all_skills = []
    for skills in SKILLS_TAXONOMY.values():
        all_skills.extend(skills)
    return list(set(all_skills))