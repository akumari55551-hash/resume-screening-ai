"""
Flask Backend API for AI Resume Screening System
Provides RESTful endpoints for resume analysis and ranking
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from io import BytesIO
import json
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Download NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# ============================================================================
# CORE FUNCTIONS
# ============================================================================

SKILLS = {
    "Programming Languages": ["python", "java", "javascript", "c++", "c#", "php", "ruby", "go", "rust", "kotlin"],
    "Data & ML": ["machine learning", "deep learning", "data analysis", "nlp", "computer vision", "tensorflow", "pytorch", "keras"],
    "Databases": ["sql", "mysql", "postgresql", "mongodb", "redis", "cassandra", "dynamodb", "elasticsearch"],
    "Cloud & DevOps": ["aws", "azure", "gcp", "docker", "kubernetes", "ci/cd", "jenkins", "terraform"],
    "Web Technologies": ["html", "css", "react", "node.js", "angular", "vue", "flask", "django"],
    "Tools & Frameworks": ["git", "agile", "scrum", "jira", "api", "rest", "graphql", "microservices"],
    "Data Engineering": ["apache spark", "hadoop", "kafka", "airflow", "etl", "data pipeline"],
    "Other": ["leadership", "communication", "problem solving", "project management"]
}

ALL_SKILLS = [skill for category in SKILLS.values() for skill in category]

def preprocess_text(text):
    """Preprocess text for analysis"""
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-zA-Z0-9\s\.]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_text_from_pdf(file_bytes):
    """Extract text from PDF"""
    try:
        reader = PdfReader(BytesIO(file_bytes))
        text = ""
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content
        return text
    except Exception as e:
        return f"Error extracting text: {str(e)}"

def extract_skills(text):
    """Extract skills from text"""
    text_lower = text.lower()
    found_skills = []
    for skill in ALL_SKILLS:
        if skill in text_lower:
            found_skills.append(skill)
    return list(set(found_skills))

def extract_years_of_experience(text):
    """Extract years of experience"""
    pattern = r'(\d+)\s*(?:years?|yrs?|years?(?:\s+of)?\s+experience)'
    matches = re.findall(pattern, text, re.IGNORECASE)
    return int(matches[0]) if matches else 0

def extract_education(text):
    """Extract education level"""
    education_keywords = {'phd': 3, 'master': 2, 'bachelor': 1, 'associate': 0.5}
    text_lower = text.lower()
    highest_level = 0
    for edu, level in education_keywords.items():
        if edu in text_lower:
            highest_level = max(highest_level, level)
    return highest_level

def calculate_skill_score(found_skills, job_description):
    """Calculate skill matching score"""
    if len(ALL_SKILLS) == 0:
        return 0
    jd_skills = extract_skills(job_description)
    if len(jd_skills) == 0:
        return 0
    matched = len([s for s in found_skills if s in jd_skills])
    return matched / len(jd_skills) if jd_skills else 0

def generate_resume_advice(resume_text, job_description=""):
    """Generate comprehensive resume improvement advice"""
    
    advice = {
        "strengths": [],
        "improvements": [],
        "missing_elements": [],
        "recommendations": [],
        "scores": {}
    }
    
    # Extract metrics
    found_skills = extract_skills(resume_text)
    years_exp = extract_years_of_experience(resume_text)
    education_level = extract_education(resume_text)
    
    advice["scores"] = {
        "skills_count": len(found_skills),
        "experience_years": years_exp,
        "education_level": education_level,
        "resume_length": len(resume_text)
    }
    
    # STRENGTHS
    if len(found_skills) >= 10:
        advice["strengths"].append("✅ Strong technical skills portfolio - many relevant skills detected")
    
    if years_exp >= 5:
        advice["strengths"].append(f"✅ Solid experience - {years_exp} years detected in resume")
    
    if education_level >= 2:
        edu_map = {1: "Bachelor's", 2: "Master's", 3: "PhD"}
        advice["strengths"].append(f"✅ Advanced education - {edu_map.get(education_level, 'advanced degree')} degree found")
    
    if len(resume_text) >= 3000:
        advice["strengths"].append("✅ Comprehensive content - resume has substantial detail and information")
    
    # Check for action verbs
    action_verbs = ["developed", "implemented", "designed", "managed", "led", "created", "built", 
                    "directed", "orchestrated", "championed", "spearheaded", "established", "optimized"]
    text_lower = resume_text.lower()
    action_verb_count = sum(1 for verb in action_verbs if verb in text_lower)
    if action_verb_count >= 10:
        advice["strengths"].append("✅ Strong action language - uses powerful verbs describing accomplishments")
    
    # IMPROVEMENTS
    if len(found_skills) < 5:
        advice["improvements"].append("⚠️ Limited skills mentioned - expand section with more relevant technical skills")
    
    if len(found_skills) < 10 and len(found_skills) >= 5:
        advice["improvements"].append("⚠️ Consider adding more skills - industry demands diverse skill sets")
    
    if years_exp == 0:
        advice["improvements"].append("⚠️ Experience years not clearly stated - use explicit year/duration mentions like '5+ years'")
    
    if years_exp > 0 and years_exp < 2:
        advice["improvements"].append("⚠️ Limited experience - focus on achievements and learning projects to compensate")
    
    if education_level == 0:
        advice["improvements"].append("⚠️ Education section unclear - explicitly mention degree type (Bachelor's, Master's, etc.)")
    
    if len(resume_text) < 2000:
        advice["improvements"].append("⚠️ Brief resume - consider expanding with more project details and achievements")
    
    if action_verb_count < 5:
        advice["improvements"].append("⚠️ Weak action language - use strong verbs like 'developed', 'implemented', 'orchestrated'")
    
    # Check for metrics/quantifiable results
    if not re.search(r'\b\d{1,3}[%\+\*]\b', resume_text):
        advice["improvements"].append("⚠️ No quantifiable metrics - add percentages, numbers showing impact (e.g., '+50% efficiency')")
    
    if not re.search(r'\$|revenue|growth|reduced|increased|improved', resume_text, re.IGNORECASE):
        advice["improvements"].append("⚠️ Limited business impact language - highlight cost savings, revenue, or efficiency gains")
    
    # MISSING ELEMENTS
    if "certification" not in resume_text.lower() and "certified" not in resume_text.lower():
        advice["missing_elements"].append("📌 No certifications mentioned - add relevant professional certifications (AWS, GCP, etc.)")
    
    if "project" not in resume_text.lower():
        advice["missing_elements"].append("📌 Projects section missing - showcase personal/professional projects with GitHub links")
    
    if "achievement" not in resume_text.lower() and "award" not in resume_text.lower() and action_verb_count < 3:
        advice["missing_elements"].append("📌 Achievement highlights weak - add awards, recognition, or major accomplishments")
    
    if "github" not in resume_text.lower() and "portfolio" not in resume_text.lower() and "link" not in resume_text.lower():
        advice["missing_elements"].append("📌 No portfolio/links mentioned - add GitHub, LinkedIn, or portfolio website")
    
    if "training" not in resume_text.lower() and "course" not in resume_text.lower() and "learning" not in resume_text.lower():
        advice["missing_elements"].append("📌 Continuous learning not highlighted - mention courses, training, or certifications")
    
    # Job description specific recommendations
    if job_description:
        jd_skills = extract_skills(job_description)
        missing_skills = [s for s in jd_skills if s not in [sk.lower() for sk in found_skills]]
        
        if missing_skills:
            advice["missing_elements"].append(f"📌 Missing required skills: {', '.join(missing_skills[:5])} - add these to resume")
        
        if len(found_skills) > 0:
            match_percentage = (len([s for s in found_skills if s in jd_skills]) / len(jd_skills) * 100) if jd_skills else 0
            advice["scores"]["job_match_percentage"] = round(match_percentage, 1)
    
    # RECOMMENDATIONS
    advice["recommendations"] = [
        "✨ Use a clean, ATS-friendly format (standard fonts, minimal graphics)",
        "✨ Tailor resume for each job - mirror keywords from job description",
        "✨ Include metrics & ROI - always quantify achievements and impact",
        "✨ Strong summary/objective - 2-3 lines explaining career goals and value",
        "✨ Recent experience first - chronological reverse order is preferred",
        "✨ Technical skills section - clearly list programming languages, tools, frameworks",
        "✨ Use LinkedIn profile link and GitHub portfolio for tech roles",
        "✨ Keep to 1-2 pages - focus on relevant, recent experience",
        "✨ Proofread carefully - spelling/grammar errors hurt your chances",
        "✨ Keywords matter - include terms from job posting to pass ATS screening"
    ]
    
    return advice

def rank_resumes(job_description, resume_contents, resume_names, weights=None):
    """Rank resumes with comprehensive scoring"""
    if weights is None:
        weights = {'similarity': 0.4, 'skills': 0.3, 'experience': 0.2, 'education': 0.1}
    
    preprocessed_jd = preprocess_text(job_description)
    documents = [preprocessed_jd] + [preprocess_text(r) for r in resume_contents]
    
    vectorizer = TfidfVectorizer(max_features=500)
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])
    similarity_scores = similarity.flatten()
    
    results = []
    for i, resume_text in enumerate(resume_contents):
        found_skills = extract_skills(resume_text)
        skill_score = calculate_skill_score(found_skills, job_description)
        similarity_score = similarity_scores[i]
        years_exp = extract_years_of_experience(resume_text)
        education_level = extract_education(resume_text)
        
        experience_score = min(years_exp / 30, 1.0)
        
        final_score = (
            weights['similarity'] * similarity_score +
            weights['skills'] * skill_score +
            weights['experience'] * experience_score +
            weights['education'] * education_level
        )
        
        results.append({
            "candidate_name": resume_names[i],
            "final_score": round(final_score, 3),
            "similarity_score": round(similarity_score, 3),
            "skill_match_score": round(skill_score, 3),
            "experience_years": years_exp,
            "education_level": education_level,
            "skills_found": found_skills,
            "skills_count": len(found_skills)
        })
    
    # Sort by final score
    results.sort(key=lambda x: x['final_score'], reverse=True)
    
    # Add rank
    for idx, result in enumerate(results, 1):
        result['rank'] = idx
    
    return results

# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})

@app.route('/api/analyze', methods=['POST'])
def analyze_resumes():
    """
    Analyze resumes against job description
    
    Request body:
    {
        "job_description": "string",
        "resumes": [
            {"name": "candidate1.pdf", "content": "base64_encoded_pdf"}
        ],
        "weights": {"similarity": 0.4, "skills": 0.3, ...}  # optional
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        job_description = data.get('job_description', '').strip()
        resumes = data.get('resumes', [])
        weights = data.get('weights')
        
        if not job_description:
            return jsonify({"error": "Job description is required"}), 400
        
        if not resumes or len(resumes) == 0:
            return jsonify({"error": "At least one resume is required"}), 400
        
        # Extract resume contents
        resume_contents = []
        resume_names = []
        
        for resume in resumes:
            if isinstance(resume, dict):
                name = resume.get('name', 'unknown.pdf')
                content = resume.get('content', '')
                resume_names.append(name)
                resume_contents.append(content)
            else:
                return jsonify({"error": "Invalid resume format"}), 400
        
        # Rank resumes
        if weights:
            results = rank_resumes(job_description, resume_contents, resume_names, weights)
        else:
            results = rank_resumes(job_description, resume_contents, resume_names)
        
        return jsonify({
            "status": "success",
            "timestamp": datetime.now().isoformat(),
            "results": results,
            "total_candidates": len(results),
            "top_candidate": results[0] if results else None
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/extract-resume', methods=['POST'])
def extract_resume():
    """Extract text from uploaded PDF resume"""
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        if not file.filename.endswith('.pdf'):
            return jsonify({"error": "Only PDF files are supported"}), 400
        
        file_bytes = file.read()
        text = extract_text_from_pdf(file_bytes)
        
        if text.startswith("Error"):
            return jsonify({"error": text}), 500
        
        # Extract metadata
        skills = extract_skills(text)
        experience = extract_years_of_experience(text)
        education = extract_education(text)
        
        return jsonify({
            "status": "success",
            "filename": file.filename,
            "extracted_text": text[:500] + "..." if len(text) > 500 else text,
            "skills": skills,
            "experience_years": experience,
            "education_level": education,
            "text_length": len(text)
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/skills', methods=['GET'])
def get_skills():
    """Get available skills database"""
    return jsonify({
        "status": "success",
        "skills_database": SKILLS,
        "total_skills": len(ALL_SKILLS),
        "all_skills": sorted(ALL_SKILLS)
    })

@app.route('/api/scoring-info', methods=['GET'])
def scoring_info():
    """Get information about scoring algorithm"""
    return jsonify({
        "status": "success",
        "formula": "Final Score = 0.4×Similarity + 0.3×SkillMatch + 0.2×Experience + 0.1×Education",
        "weights": {
            "similarity": 0.4,
            "skills": 0.3,
            "experience": 0.2,
            "education": 0.1
        },
        "description": {
            "similarity": "TF-IDF cosine similarity between job description and resume",
            "skills": "Percentage of required skills found in resume",
            "experience": "Years of relevant experience (normalized)",
            "education": "Academic qualification level"
        }
    })

@app.route('/api/resume-advice', methods=['POST'])
def resume_advice():
    """Get AI-powered resume improvement advice"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        resume_text = data.get('resume_text', '').strip()
        job_description = data.get('job_description', '').strip()
        
        if not resume_text:
            return jsonify({"error": "Resume text is required"}), 400
        
        # Generate advice
        advice = generate_resume_advice(resume_text, job_description)
        
        return jsonify({
            "status": "success",
            "timestamp": datetime.now().isoformat(),
            "advice": advice
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "Internal server error"}), 500

# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    app.run(debug=True, port=5000)
