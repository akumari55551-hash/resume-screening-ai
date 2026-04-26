"""
Configuration file for AI Resume Screening System
"""

# ============================================================================
# SCORING WEIGHTS
# ============================================================================

SCORING_WEIGHTS = {
    'similarity': 0.4,      # TF-IDF cosine similarity
    'skills': 0.3,          # Skill matching percentage
    'experience': 0.2,      # Years of experience
    'education': 0.1        # Education level
}

# ============================================================================
# SKILL CATEGORIES
# ============================================================================

SKILL_CATEGORIES = {
    "Programming Languages": [
        "python", "java", "javascript", "c++", "c#", "php", "ruby", 
        "go", "rust", "kotlin", "typescript", "swift", "scala"
    ],
    "Data & ML": [
        "machine learning", "deep learning", "data analysis", "nlp", 
        "computer vision", "tensorflow", "pytorch", "keras", 
        "scikit-learn", "pandas", "numpy", "data science"
    ],
    "Databases": [
        "sql", "mysql", "postgresql", "mongodb", "redis", "cassandra",
        "dynamodb", "elasticsearch", "firebase", "sqlite", "oracle"
    ],
    "Cloud & DevOps": [
        "aws", "azure", "gcp", "docker", "kubernetes", "ci/cd",
        "jenkins", "terraform", "ansible", "prometheus", "grafana"
    ],
    "Web Technologies": [
        "html", "css", "react", "node.js", "angular", "vue", "flask",
        "django", "express", "graphql", "rest api", "websocket"
    ],
    "Tools & Frameworks": [
        "git", "agile", "scrum", "jira", "api", "rest", "graphql",
        "microservices", "soap", "rpc", "maven", "gradle"
    ],
    "Data Engineering": [
        "apache spark", "hadoop", "kafka", "airflow", "etl", "data pipeline",
        "data warehouse", "bigquery", "redshift", "hive", "pig"
    ],
    "Other": [
        "leadership", "communication", "problem solving", "project management",
        "business analysis", "requirements gathering", "documentation"
    ]
}

# ============================================================================
# EDUCATION LEVELS
# ============================================================================

EDUCATION_LEVELS = {
    'phd': 3,
    'doctorate': 3,
    'master': 2,
    'masters': 2,
    'bachelor': 1,
    'bachelors': 1,
    'associate': 0.5,
    'diploma': 0.3
}

# ============================================================================
# SCORE THRESHOLDS
# ============================================================================

RECOMMENDATION_THRESHOLDS = {
    'highly_recommended': 0.7,    # >= 70%
    'consider': 0.5,               # >= 50%, < 70%
    'review': 0.0                  # < 50%
}

# ============================================================================
# TEXT PREPROCESSING
# ============================================================================

TEXT_PREPROCESSING = {
    'max_features': 500,           # Max TF-IDF features
    'lowercase': True,
    'remove_urls': True,
    'remove_emails': True,
    'remove_special_chars': True,
    'normalize_whitespace': True
}

# ============================================================================
# EXPERIENCE NORMALIZATION
# ============================================================================

EXPERIENCE = {
    'max_years': 30,               # Maximum for normalization
    'min_years': 0
}

# ============================================================================
# API CONFIGURATION
# ============================================================================

API_CONFIG = {
    'flask_port': 5000,
    'flask_debug': False,
    'cors_enabled': True,
    'max_upload_size_mb': 50
}

# ============================================================================
# STREAMLIT CONFIGURATION
# ============================================================================

STREAMLIT_CONFIG = {
    'page_title': 'AI Resume Screening',
    'layout': 'wide',
    'theme': 'dark'
}

# ============================================================================
# LOGGING
# ============================================================================

LOGGING_CONFIG = {
    'level': 'INFO',
    'file': 'resume_screening.log',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
}

# ============================================================================
# FEATURE EXTRACTION
# ============================================================================

FEATURE_EXTRACTION = {
    'extract_experience': True,
    'extract_education': True,
    'extract_skills': True,
    'extract_text_metrics': True
}
