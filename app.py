import streamlit as st
import pandas as pd
import numpy as np
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
from collections import Counter
from datetime import datetime
import io
import plotly.graph_objects as go
import plotly.express as px

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="AI Resume Screening", layout="wide")

# ---------- APPLE COLOR PALETTE & MODERN CSS ----------
st.markdown("""
<style>
/* Starbucks Font & Warm Background */
* {
    font-family: "Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg, #1E4D2B 0%, #2D5F3F 50%, #1B4D2F 100%);
    color: #F5F5F0;
    font-family: "Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    word-wrap: break-word;
    overflow-wrap: anywhere;
}

.stApp, .stMarkdown, .stText, .stButton>button, .metric-box, .card, .stContainer, .streamlit-expanderHeader {
    white-space: normal !important;
}

.stFileUploader,
.stFileUploader label,
.stFileUploader button,
.stFileUploader span {
    white-space: nowrap !important;
    overflow-wrap: normal !important;
}

.streamlit-expanderHeader {
    min-height: 3rem;
    line-height: 1.3;
    padding: 0.75rem 0.9rem !important;
    display: flex;
    align-items: center;
}

.streamlit-expanderHeader > div,
.streamlit-expanderHeader > button {
    white-space: normal !important;
}

/* Headers - Forest Green */
h1, h2, h3 {
    color: #7FD4B4;
    font-weight: 700;
    letter-spacing: -0.3px;
    font-family: "Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
}

h1 {
    font-size: 2.5em;
    margin-bottom: 10px;
    color: #7FD4B4;
}

/* Cards - Nature-Inspired Style */
.card {
    background: linear-gradient(135deg, #2D5F3F 0%, #3A6B4A 100%);
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #4A8F5E;
    box-shadow: 0px 2px 8px rgba(0, 0, 0, 0.2);
    margin-bottom: 15px;
}

/* Buttons - Forest Green */
.stButton>button {
    background: linear-gradient(90deg, #4A8F5E 0%, #5AA870 100%);
    color: #F5F5F0;
    border-radius: 12px;
    border: none;
    box-shadow: 0px 2px 8px rgba(74, 143, 94, 0.3);
    font-weight: 600;
    padding: 10px 24px;
    transition: all 0.3s ease;
}

.stButton>button:hover {
    box-shadow: 0px 4px 16px rgba(74, 143, 94, 0.5);
    transform: translateY(-1px);
    background: linear-gradient(90deg, #5AA870 0%, #6FB980 100%);
}

/* Progress Bars - Nature Green */
.stProgress > div > div {
    background: linear-gradient(90deg, #4A8F5E 0%, #6FB980 100%);
    height: 8px;
    border-radius: 4px;
}

/* Metrics */
.metric-box {
    background: linear-gradient(135deg, #2D5F3F 0%, #3A6B4A 100%);
    border: 1px solid #4A8F5E;
    border-radius: 18px;
    padding: 15px;
    text-align: center;
    box-shadow: 0px 1px 3px rgba(0, 0, 0, 0.15);
    color: #F5F5F0;
}

/* Containers */
.stContainer {
    background: #2D5F3F;
    border: 1px solid #4A8F5E;
    border-radius: 18px;
    padding: 15px;
    box-shadow: 0px 1px 3px rgba(0, 0, 0, 0.15);
    color: #F5F5F0;
}

/* Expanders - Nature Style */
.streamlit-expanderHeader {
    background: #3A6B4A;
    border-radius: 12px;
    border: 1px solid #4A8F5E;
}

/* Text Areas */
.stTextArea textarea {
    background-color: #2D5F3F;
    border: 1px solid #4A8F5E;
    border-radius: 10px;
    color: #F5F5F0;
}

/* Chat Messages */
.stChatMessage {
    background: #3A6B4A;
    border-radius: 18px;
    color: #F5F5F0;
}

/* Divider */
.divider {
    border-top: 1px solid #4A8F5E;
    margin: 20px 0;
}

/* Success/Warning/Info Messages */
.stSuccess {
    background-color: rgba(90, 168, 112, 0.2);
    border-left: 4px solid #4A8F5E;
    border-radius: 10px;
    padding: 12px 15px;
    color: #F5F5F0;
}

.stError {
    background-color: rgba(212, 114, 95, 0.2);
    border-left: 4px solid #D4725F;
    border-radius: 10px;
    padding: 12px 15px;
    color: #F5F5F0;
}

.stWarning {
    background-color: rgba(212, 165, 116, 0.2);
    border-left: 4px solid #D4A574;
    border-radius: 10px;
    padding: 12px 15px;
    color: #F5F5F0;
}

.stInfo {
    background-color: rgba(74, 143, 94, 0.2);
    border-left: 4px solid #4A8F5E;
    border-radius: 10px;
    padding: 12px 15px;
}
</style>
""", unsafe_allow_html=True)

# ========== VISUALIZATION FUNCTIONS ==========
def create_score_distribution_chart(results_df):
    """Create a beautiful score distribution chart"""
    fig = px.bar(
        results_df.sort_values('final_score', ascending=False),
        x='Candidate',
        y=['final_score', 'similarity', 'skill_match'],
        title='📊 Comprehensive Score Comparison',
        barmode='group',
        color_discrete_sequence=['#4A8F5E', '#6FB980', '#7FD4B4']
    )
    fig.update_layout(
        template='plotly',
        plot_bgcolor='#2D5F3F',
        paper_bgcolor='#1E4D2B',
        font=dict(color='#F5F5F0', family='"Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'),
        hovermode='x unified',
        height=400,
        xaxis_title='Candidates',
        yaxis_title='Score (0-1)',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
        margin=dict(l=50, r=50, t=80, b=50)
    )
    return fig

def create_skills_distribution_chart(results_df):
    """Create skills distribution pie chart"""
    top_candidate = results_df.iloc[0] if len(results_df) > 0 else None
    if top_candidate is None or not top_candidate['Skills']:
        return None
    
    # Categorize skills
    skill_categories = {
        'Programming': ['python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust'],
        'Data/ML': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'data analysis'],
        'Cloud/DevOps': ['aws', 'azure', 'gcp', 'docker', 'kubernetes'],
        'Web': ['react', 'node.js', 'angular', 'vue', 'django'],
        'Database': ['sql', 'mongodb', 'postgresql', 'redis'],
        'Other': []
    }
    
    skill_counts = {cat: 0 for cat in skill_categories}
    skills = [s.lower() for s in top_candidate['Skills']]
    
    for skill in skills:
        categorized = False
        for cat, skill_list in skill_categories.items():
            if cat != 'Other' and any(s in skill for s in skill_list):
                skill_counts[cat] += 1
                categorized = True
                break
        if not categorized:
            skill_counts['Other'] += 1
    
    skill_counts = {k: v for k, v in skill_counts.items() if v > 0}
    
    fig = px.pie(
        values=list(skill_counts.values()),
        names=list(skill_counts.keys()),
        title=f"🎯 Skills Distribution - {top_candidate['Candidate']}",
        color_discrete_sequence=['#4A8F5E', '#6FB980', '#7FD4B4', '#5AA870', '#8FE6C6', '#9BEFD9']
    )
    fig.update_layout(
        template='plotly',
        plot_bgcolor='#2D5F3F',
        paper_bgcolor='#1E4D2B',
        font=dict(color='#F5F5F0', family='"Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'),
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    return fig

def create_experience_chart(results_df):
    """Create experience vs skill match chart"""
    fig = px.scatter(
        results_df,
        x='Experience',
        y='skill_match',
        size='final_score',
        color='final_score',
        hover_data=['Candidate', 'similarity'],
        title='📈 Experience vs Skill Match Analysis',
        color_continuous_scale=['#8B6B47', '#6FB980', '#4A8F5E'],
        size_max=60
    )
    fig.update_layout(
        template='plotly',
        plot_bgcolor='#2D5F3F',
        paper_bgcolor='#1E4D2B',
        font=dict(color='#F5F5F0', family='"Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'),
        hovermode='closest',
        height=400,
        xaxis_title='Years of Experience',
        yaxis_title='Skill Match Score',
        margin=dict(l=50, r=50, t=80, b=50)
    )
    return fig

def create_score_breakdown_chart(final_score, similarity, skill_match, experience, education):
    """Create score breakdown radar chart"""
    fig = go.Figure(data=go.Scatterpolar(
        r=[final_score * 100, similarity * 100, skill_match * 100, experience * 100, education * 100],
        theta=['Final Score', 'Similarity', 'Skill Match', 'Experience', 'Education'],
        fill='toself',
        fillcolor='rgba(74, 143, 94, 0.35)',
        line=dict(color='#7FD4B4', width=2)
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='#2D5F3F',
            radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(color='#F5F5F0')),
            angularaxis=dict(tickfont=dict(color='#F5F5F0'))
        ),
        template='plotly',
        paper_bgcolor='#1E4D2B',
        font=dict(color='#F5F5F0', family='"Sodo Sans", "Proxima Nova", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'),
        title='🎯 Score Breakdown Analysis',
        height=400,
        margin=dict(l=80, r=80, t=80, b=80)
    )
    return fig

# ========== RESUME ADVICE GENERATION FUNCTION ==========
def generate_resume_advice(resume_text, job_description=""):
    """Generate comprehensive resume improvement advice"""
    
    advice = {
        "strengths": [],
        "improvements": [],
        "missing_elements": [],
        "recommendations": [],
        "scores": {}
    }
    
    # Extract helper functions
    def extract_skills(text):
        text_lower = text.lower()
        SKILLS_LIST = ["python", "java", "javascript", "c++", "c#", "php", "ruby", "go", "rust", "kotlin",
                      "machine learning", "deep learning", "data analysis", "nlp", "computer vision", "tensorflow", "pytorch",
                      "sql", "mysql", "postgresql", "mongodb", "redis", "cassandra", "dynamodb",
                      "aws", "azure", "gcp", "docker", "kubernetes", "ci/cd", "jenkins", "terraform",
                      "react", "node.js", "angular", "vue", "flask", "django", "html", "css",
                      "git", "agile", "scrum", "jira", "api", "rest", "graphql", "microservices"]
        found_skills = []
        for skill in SKILLS_LIST:
            if skill in text_lower:
                found_skills.append(skill)
        return list(set(found_skills))
    
    def extract_years_of_experience(text):
        pattern = r'(\d+)\s*(?:years?|yrs?|years?(?:\s+of)?\s+experience)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        return int(matches[0]) if matches else 0
    
    def extract_education(text):
        education_keywords = {'phd': 3, 'master': 2, 'bachelor': 1, 'associate': 0.5}
        text_lower = text.lower()
        highest_level = 0
        for edu, level in education_keywords.items():
            if edu in text_lower:
                highest_level = max(highest_level, level)
        return highest_level
    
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

# ---------- TITLE ----------
st.markdown("""
<div style="text-align: center; padding: 30px 0; background: linear-gradient(135deg, rgba(77, 166, 255, 0.1) 0%, rgba(50, 120, 200, 0.1) 100%); border-radius: 15px; border: 1px solid rgba(77, 166, 255, 0.2); margin-bottom: 30px;">
    <h1 style="margin: 0; color: #7FD4B4; font-size: 2.8em; text-shadow: 0px 0px 10px rgba(127, 212, 180, 0.25);">🚀 AI Resume Screening & Ranking System</h1>
    <p style="margin: 10px 0 0 0; color: #a0a8ff; font-size: 1.1em;">Advanced AI-Powered Resume Analysis with Intelligent Recommendations</p>
</div>
""", unsafe_allow_html=True)

# ---------- TABS ----------
tab1, tab2 = st.tabs(["📄 Resume Analysis", "💬 Help Chat"])

with tab1:
    # ---------- INPUT ----------
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(77, 166, 255, 0.1) 0%, rgba(50, 120, 200, 0.1) 100%); 
                border: 1px solid rgba(77, 166, 255, 0.2); border-radius: 15px; padding: 20px; margin-bottom: 20px;">
        <h3 style="margin: 0 0 15px 0; color: #7FD4B4;">📋 Setup Your Analysis</h3>
        <p style="margin: 0; color: #a0a8ff;">Enter job requirements and upload candidate resumes for automated screening</p>
    </div>
    """, unsafe_allow_html=True)
    
    job_description = st.text_area("📌 Job Description", height=150, placeholder="Paste the job description here...")
    st.markdown("**📂 Resume PDFs**")
    uploaded_files = st.file_uploader("", accept_multiple_files=True, type=['pdf'])

    # ---------- COMPREHENSIVE SKILLS DATABASE ----------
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

    # ---------- PREPROCESSING FUNCTIONS ----------
    def preprocess_text(text):
        """Preprocess text: lowercase, remove URLs, emails, special chars"""
        text = text.lower()
        text = re.sub(r'http\S+|www\S+', '', text)  # Remove URLs
        text = re.sub(r'\S+@\S+', '', text)  # Remove emails
        text = re.sub(r'[^a-zA-Z0-9\s\.]', ' ', text)  # Remove special chars
        text = re.sub(r'\s+', ' ', text).strip()  # Remove extra whitespace
        return text

    def extract_text(file):
        """Extract text from PDF file"""
        try:
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                content = page.extract_text()
                if content:
                    text += content
            return text
        except:
            return ""

    def extract_skills(text):
        """Extract skills from text using pattern matching"""
        text_lower = text.lower()
        found_skills = []
        for skill in ALL_SKILLS:
            if skill in text_lower:
                found_skills.append(skill)
        return list(set(found_skills))

    def extract_years_of_experience(text):
        """Extract years of experience from text"""
        pattern = r'(\d+)\s*(?:years?|yrs?|years?(?:\s+of)?\s+experience)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        return int(matches[0]) if matches else 0

    def extract_education(text):
        """Extract education level from text"""
        education_keywords = {'phd': 3, 'master': 2, 'bachelor': 1, 'associate': 0.5}
        text_lower = text.lower()
        highest_level = 0
        for edu, level in education_keywords.items():
            if edu in text_lower:
                highest_level = max(highest_level, level)
        return highest_level

    def calculate_skill_score(found_skills, job_description):
        """Calculate skill matching score (0-1)"""
        if len(ALL_SKILLS) == 0:
            return 0
        jd_skills = extract_skills(job_description)
        if len(jd_skills) == 0:
            return 0
        matched = len([s for s in found_skills if s in jd_skills])
        return matched / len(jd_skills) if jd_skills else 0

    def calculate_similarity_score(job_description, resume_text):
        """Calculate TF-IDF cosine similarity"""
        try:
            vectorizer = TfidfVectorizer(max_features=500)
            documents = [job_description, resume_text]
            tfidf_matrix = vectorizer.fit_transform(documents)
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
            return float(similarity[0][0])
        except:
            return 0

    # ---------- ANALYSIS BUTTON ----------
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        analyze_btn = st.button("🔍 Analyze Resumes", use_container_width=True)
    with col2:
        reset_btn = st.button("🔄 Reset", use_container_width=True)
    
    if reset_btn:
        st.session_state.clear()
        st.rerun()

    if analyze_btn:
        if not job_description or not uploaded_files:
            st.warning("⚠️ Please enter job description and upload resumes")
        else:
            with st.spinner("🔬 Analyzing resumes..."):
                resumes = []
                file_names = []

                # Extract text from PDFs
                for file in uploaded_files:
                    text = extract_text(file)
                    if text.strip():
                        resumes.append(text)
                        file_names.append(file.name)

                if not resumes:
                    st.error("❌ No readable resumes found")
                else:
                    # TF-IDF Vectorization
                    preprocessed_jd = preprocess_text(job_description)
                    documents = [preprocessed_jd] + [preprocess_text(r) for r in resumes]
                    vectorizer = TfidfVectorizer(max_features=500)
                    tfidf_matrix = vectorizer.fit_transform(documents)

                    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])
                    similarity_scores = similarity.flatten()

                    results = []

                    # Calculate comprehensive scores
                    for i, resume in enumerate(resumes):
                        found_skills = extract_skills(resume)
                        skill_match_score = calculate_skill_score(found_skills, job_description)
                        similarity_score = similarity_scores[i]
                        years_exp = extract_years_of_experience(resume)
                        education_level = extract_education(resume)
                        
                        # Normalized experience score
                        experience_score = min(years_exp / 30, 1.0)

                        # Weighted final score
                        final_score = (
                            0.4 * similarity_score +
                            0.3 * skill_match_score +
                            0.2 * experience_score +
                            0.1 * education_level
                        )

                        results.append({
                            "Candidate": file_names[i],
                            "final_score": final_score,
                            "similarity": similarity_score,
                            "skill_match": skill_match_score,
                            "Experience": years_exp,
                            "Skills": found_skills,
                            "Skill Count": len(found_skills)
                        })

                    # Sort by final score
                    results = sorted(results, key=lambda x: x["final_score"], reverse=True)
                    results_df = pd.DataFrame(results)

                    # ---------- DISPLAY RESULTS ----------
                    st.subheader("🏆 Ranked Candidates")
                    
                    # ========== ADVANCED DASHBOARD ==========
                    # Summary metrics with enhanced styling
                    st.markdown("### 📊 **Analysis Overview**")
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.markdown("""
                        <div class="metric-box">
                            <h3 style="color: #7FD4B4; margin: 0;">📋</h3>
                            <h2 style="margin: 10px 0 5px 0;">{}</h2>
                            <p style="margin: 0; color: #a0a8ff;">Total Candidates</p>
                        </div>
                        """.format(len(results_df)), unsafe_allow_html=True)
                    
                    with col2:
                        top_score = results_df['final_score'].max()
                        st.markdown("""
                        <div class="metric-box">
                            <h3 style="color: #4dff4d; margin: 0;">⭐</h3>
                            <h2 style="margin: 10px 0 5px 0;">{:.1%}</h2>
                            <p style="margin: 0; color: #a0a8ff;">Top Score</p>
                        </div>
                        """.format(top_score), unsafe_allow_html=True)
                    
                    with col3:
                        avg_score = results_df['final_score'].mean()
                        st.markdown("""
                        <div class="metric-box">
                            <h3 style="color: #00d4ff; margin: 0;">📈</h3>
                            <h2 style="margin: 10px 0 5px 0;">{:.1%}</h2>
                            <p style="margin: 0; color: #a0a8ff;">Average Score</p>
                        </div>
                        """.format(avg_score), unsafe_allow_html=True)
                    
                    with col4:
                        avg_skills = results_df['Skill Count'].mean()
                        st.markdown("""
                        <div class="metric-box">
                            <h3 style="color: #ffaa00; margin: 0;">💼</h3>
                            <h2 style="margin: 10px 0 5px 0;">{:.1f}</h2>
                            <p style="margin: 0; color: #a0a8ff;">Avg Skills</p>
                        </div>
                        """.format(avg_skills), unsafe_allow_html=True)
                    
                    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
                    
                    # ========== VISUALIZATIONS ==========
                    st.markdown("### 📊 **Comprehensive Analytics**")
                    
                    # Score distribution chart
                    col1, col2 = st.columns(2)
                    with col1:
                        fig_scores = create_score_distribution_chart(results_df)
                        st.plotly_chart(fig_scores, use_container_width=True)
                    
                    with col2:
                        fig_experience = create_experience_chart(results_df)
                        st.plotly_chart(fig_experience, use_container_width=True)
                    
                    # Skills and top candidate breakdown
                    col1, col2 = st.columns(2)
                    with col1:
                        fig_skills = create_skills_distribution_chart(results_df)
                        if fig_skills:
                            st.plotly_chart(fig_skills, use_container_width=True)
                    
                    with col2:
                        # Top candidate score breakdown
                        if len(results) > 0:
                            top = results[0]
                            fig_breakdown = create_score_breakdown_chart(
                                top['final_score'],
                                top['similarity'],
                                top['skill_match'],
                                min(top['Experience'] / 30, 1.0),
                                0.7  # Example education level
                            )
                            st.plotly_chart(fig_breakdown, use_container_width=True)
                    
                    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
                    
                    # ========== CANDIDATE DETAILS ==========
                    st.markdown("### 🎯 **Detailed Candidate Analysis**")
                    for idx, res in enumerate(results, 1):
                        # Determine color based on score
                        if res['final_score'] >= 0.8:
                            score_color = "#4dff4d"  # Green
                            recommendation = "✅ **EXCELLENT MATCH**"
                        elif res['final_score'] >= 0.6:
                            score_color = "#00d4ff"  # Cyan
                            recommendation = "⭐ **STRONG CANDIDATE**"
                        elif res['final_score'] >= 0.4:
                            score_color = "#ffaa00"  # Orange
                            recommendation = "👀 **REVIEW CAREFULLY**"
                        else:
                            score_color = "#ff6b6b"  # Red
                            recommendation = "❌ **WEAK MATCH**"
                        
                        with st.container(border=True):
                            # Header with rank and name
                            st.markdown(f"""
                            <div style="background: linear-gradient(90deg, {score_color}33 0%, transparent 100%); 
                                        padding: 15px; border-radius: 10px; margin: -15px -15px 15px -15px;">
                                <h2 style="margin: 0; color: {score_color};">#{idx} - {res['Candidate']}</h2>
                                <p style="margin: 5px 0 0 0; color: #a0a8ff;">{recommendation}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Score breakdown with progress bars
                            st.markdown("**📊 Score Breakdown:**")
                            
                            # Final Score
                            col1, col2 = st.columns([3, 1])
                            with col1:
                                final_pct = res['final_score'] * 100
                                st.progress(res['final_score'], text=f"Final Score: {final_pct:.1f}%")
                            with col2:
                                st.markdown(f"<h3 style='color: {score_color}; margin: 0; text-align: center;'>{final_pct:.1f}%</h3>", unsafe_allow_html=True)
                            
                            # Score components
                            score_cols = st.columns(3)
                            with score_cols[0]:
                                sim_pct = res['similarity'] * 100
                                st.progress(res['similarity'], text=f"Similarity: {sim_pct:.1f}%")
                            with score_cols[1]:
                                skill_pct = res['skill_match'] * 100
                                st.progress(res['skill_match'], text=f"Skill Match: {skill_pct:.1f}%")
                            with score_cols[2]:
                                exp_score = min(res['Experience'] / 30, 1.0)
                                exp_text = f"Experience: {res['Experience']} yrs"
                                st.progress(exp_score, text=exp_text)
                            
                            st.markdown("---")
                            
                            # Skills section with tags
                            if res['Skills']:
                                st.markdown(f"**💼 Skills Found ({len(res['Skills'])}):**")
                                # Create skill tags with colors
                                skill_html = ""
                                for i, skill in enumerate(res['Skills'][:12]):
                                    colors = ['#4A8F5E', '#6FB980', '#7FD4B4', '#5AA870', '#8FE6C6', '#9BEFD9']
                                    color = colors[i % len(colors)]
                                    skill_html += f'<span style="background: {color}33; border: 1px solid {color}; color: {color}; padding: 5px 10px; border-radius: 20px; margin: 3px; display: inline-block; font-size: 0.85em;">{skill}</span>'
                                
                                if len(res['Skills']) > 12:
                                    skill_html += f'<span style="background: #666; color: #aaa; padding: 5px 10px; border-radius: 20px; margin: 3px; display: inline-block; font-size: 0.85em;">+{len(res["Skills"])-12} more</span>'
                                
                                st.markdown(skill_html, unsafe_allow_html=True)
                            else:
                                st.markdown("*No skills found*")
                            
                            st.markdown("---")
                            
                            # ========== RESUME ADVICE SECTION ==========
                            with st.expander("💡 **Resume Improvement Advice**", expanded=False):
                                # Generate advice for this resume
                                resume_advice = generate_resume_advice(res['Skills'] and str(res), job_description)
                                
                                # Display advice metrics
                                advice_col1, advice_col2, advice_col3 = st.columns(3)
                                with advice_col1:
                                    st.metric("Skills Count", resume_advice["scores"]["skills_count"])
                                with advice_col2:
                                    st.metric("Experience (years)", resume_advice["scores"]["experience_years"])
                                with advice_col3:
                                    st.metric("Resume Length", f"{resume_advice['scores']['resume_length']} chars")
                                
                                st.markdown("---")
                                
                                # Strengths
                                if resume_advice["strengths"]:
                                    st.markdown("#### 🌟 **Your Strengths:**")
                                    for strength in resume_advice["strengths"]:
                                        st.markdown(f"- {strength}")
                                else:
                                    st.markdown("*No major strengths identified - focus on improvements below*")
                                
                                st.markdown("---")
                                
                                # Areas to Improve
                                if resume_advice["improvements"]:
                                    st.markdown("#### 🔧 **Areas to Improve:**")
                                    for improvement in resume_advice["improvements"]:
                                        st.warning(improvement, icon="⚠️")
                                
                                st.markdown("---")
                                
                                # Missing Elements
                                if resume_advice["missing_elements"]:
                                    st.markdown("#### 📋 **Missing Elements:**")
                                    for missing in resume_advice["missing_elements"]:
                                        st.info(missing, icon="📌")
                                
                                st.markdown("---")
                                
                                # Recommendations
                                st.markdown("#### 💬 **Top Recommendations for Resume Enhancement:**")
                                recommendation_text = "\n".join(resume_advice["recommendations"])
                                st.markdown(recommendation_text)

                    # Export results
                    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
                    st.markdown("""
                    <div style="background: linear-gradient(135deg, rgba(77, 166, 255, 0.1) 0%, rgba(50, 120, 200, 0.1) 100%); 
                                border: 1px solid rgba(77, 166, 255, 0.3); border-radius: 12px; padding: 20px; margin-bottom: 20px;">
                        <h3 style="margin: 0 0 15px 0; color: #7FD4B4;">📥 Export Your Results</h3>
                        <p style="margin: 0; color: #a0a8ff;">Download the complete analysis report in CSV format for further review and sharing.</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
# CSV export
                    csv_data = results_df[['Candidate', 'final_score', 'similarity', 'skill_match', 'Experience', 'Skill Count']].copy()
                    csv_string = csv_data.to_csv(index=False)
                    
                    export_col1, export_col2, export_col3 = st.columns([1, 1, 2])
                    with export_col1:
                        st.download_button(
                            label="📊 Download CSV",
                            data=csv_string,
                            file_name=f"screening_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                            mime="text/csv",
                            use_container_width=True
                        )
                    with export_col2:
                        # Add a summary text for export
                        summary_text = f"""Resume Screening Summary
Total Candidates: {len(results_df)}
Top Score: {results_df['final_score'].max():.1%}
Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
                        st.download_button(
                            label="📝 Download Summary",
                            data=summary_text,
                            file_name=f"screening_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    st.markdown("""
                    <div style="background: linear-gradient(135deg, rgba(77, 255, 77, 0.15) 0%, rgba(50, 200, 50, 0.15) 100%); 
                                border: 1px solid rgba(77, 255, 77, 0.3); border-radius: 12px; padding: 15px; text-align: center; margin-top: 20px;">
                        <h3 style="margin: 0; color: #4dff4d;">✅ Analysis Complete!</h3>
                        <p style="margin: 5px 0 0 0; color: #90ff90;">All candidates have been analyzed and ranked successfully.</p>
                    </div>
                    """, unsafe_allow_html=True)

with tab2:
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(77, 166, 255, 0.1) 0%, rgba(50, 120, 200, 0.1) 100%); 
                border: 1px solid rgba(77, 166, 255, 0.2); border-radius: 15px; padding: 20px; margin-bottom: 20px;">
        <h2 style="margin: 0 0 10px 0; color: #7FD4B4;">💬 AI Assistant</h2>
        <p style="margin: 0; color: #a0a8ff;">Ask me anything about resume screening, improvement tips, and best practices!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chat history in session state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # Chatbot knowledge base
    knowledge_base = {
        "help": "🎯 This AI Resume Screening system helps you automatically rank candidates based on job requirements. Upload resumes, enter job description, and get instant rankings with AI-powered improvement advice!",
        "how to use": "📋 Step-by-step:\n1. **Tab 1 - Resume Analysis**: Enter detailed job description\n2. Upload PDF resume files\n3. Click '🔍 Analyze Resumes'\n4. View ranked candidates with scores\n5. Click '💡 Resume Improvement Advice' for personalized suggestions\n6. Download results as CSV",
        "how does it work": "🔬 The system:\n- Extracts text from PDF resumes\n- Preprocesses text (cleaning, normalization)\n- Uses TF-IDF vectorization for semantic analysis\n- Calculates cosine similarity between job description and resumes\n- Extracts and matches skills\n- Combines multiple scoring factors for final ranking\n- Generates AI-powered resume improvement advice",
        "scoring": "📊 **Scoring Formula:**\nFinal Score = (40% TF-IDF Similarity) + (30% Skill Match) + (20% Experience) + (10% Education)\n- Similarity: Document similarity (0-1)\n- Skill Match: % of required skills found\n- Experience: Years of relevant experience\n- Education: Academic qualification level",
        "skills database": "💼 System checks 100+ skills including:\n✓ Programming: Python, Java, JavaScript, C++, Go, Rust\n✓ Data/ML: Machine Learning, Deep Learning, TensorFlow, PyTorch\n✓ Cloud: AWS, Azure, GCP, Docker, Kubernetes\n✓ Web: React, Node.js, Angular, Vue, Django\n✓ Databases: SQL, MongoDB, PostgreSQL, Redis\n✓ Tools: Git, Agile, API, REST, GraphQL",
        "pdf requirements": "📄 Best practices for PDFs:\n✓ Use text-based PDFs (not scanned images)\n✓ Ensure content is readable\n✓ Standard formatting works best\n✗ Avoid heavily encrypted PDFs\n✗ Avoid corrupted files",
        "troubleshoot": "🔧 Common issues & solutions:\n❌ No candidates found → Check PDF is readable\n❌ Low scores → Job description might be too vague\n❌ Wrong ranking → Try more detailed JD\n→ Re-upload cleaner resumes\n→ Ensure skills are explicitly mentioned",
        "features": "⭐ Key features:\n✓ Multi-factor ranking algorithm\n✓ Comprehensive skill extraction (100+ skills)\n✓ Experience level detection\n✓ Education qualification parsing\n✓ Real-time analysis\n✓ CSV export functionality\n✓ Recommendation badges\n✓ Detailed score breakdown\n✓ AI-powered resume improvement advice",
        "advice": "🤖 **AI Resume Improvement Advice** - After analyzing resumes, click the '💡 Resume Improvement Advice' button to get:\n✅ **Strengths** - What your resume does well\n⚠️ **Areas to Improve** - Specific weaknesses to address\n📋 **Missing Elements** - Sections that should be added\n💬 **Recommendations** - Actionable tips to enhance your resume\n\nAdvice is tailored based on your resume content and job requirements!",
        "improve resume": "💡 **Resume Improvement Tips:**\n1. **Add quantifiable metrics** - Show impact with numbers (e.g., '+50% efficiency')\n2. **Use action verbs** - Start with 'Developed', 'Implemented', 'Orchestrated'\n3. **Include certifications** - Add AWS, GCP, Kubernetes certificates\n4. **Add projects** - Link to GitHub for tech roles\n5. **Highlight achievements** - Don't just list duties\n6. **Use job keywords** - Mirror language from job posting\n7. **Keep it concise** - 1-2 pages max, focus on recent experience\n8. **Proofread** - Errors hurt your chances\n9. **ATS-friendly format** - Clean design, standard fonts\n10. **Add soft skills** - Leadership, communication, teamwork",
        "resume tips": "📝 **Resume Writing Best Practices:**\n• Include summary/objective (2-3 lines)\n• List experiences in reverse chronological order\n• Quantify achievements whenever possible\n• Use metrics: percentages, dollar amounts, time saved\n• Keep technical skills section prominent\n• For tech roles: add GitHub, portfolio, blog links\n• Tailor for each job application\n• Use clean, professional formatting\n• Ensure PDF exports correctly\n• Have 2-3 people review it",
        "resume format": "📄 **Resume Format Guide:**\n**Header:** Name, phone, email, LinkedIn, GitHub\n**Summary:** 2-3 lines of career overview\n**Technical Skills:** Categorized (Languages, Frameworks, Cloud, Tools)\n**Professional Experience:** Most recent first, with metrics\n**Projects:** Notable personal/professional projects with links\n**Education:** Degree, university, graduation date\n**Certifications:** Professional credentials and training\n**Optional:** Awards, publications, volunteer work\n\n⭐ **Pro tip:** ATS systems prefer simple, clean formatting!",
        "improvements": "🚀 Future enhancements:\n• Advanced NLP with spaCy\n• Resume quality scoring\n• API endpoints for ATS integration\n• Multi-language support\n• Cloud deployment options\n• Historical data tracking\n• Custom skill databases",
        "contact": "📧 For questions or feedback about this system, check the project repository or contact the development team.",
        "default": "🤖 I'm your AI Resume Screening & Advice Assistant! Ask me about:\n'how to use' | 'advice' | 'improve resume' | 'resume tips' | 'scoring' | 'skills database' | 'troubleshoot' | 'features'"
    }
    # Additional Q&A pairs for better matching
    qa_pairs = {
        "weights": knowledge_base["scoring"],
        "algorithm": knowledge_base["how does it work"],
        "resume": knowledge_base["pdf requirements"],
        "pdf": knowledge_base["pdf requirements"],
        "candidate": knowledge_base["features"],
        "ranking": knowledge_base["scoring"],
        "export": "📊 You can download results as CSV by clicking the '📊 Download CSV' button after analysis!",
        "time": "⚡ Analysis is instant! Usually completes in just a few seconds depending on resume count.",
        "suggestion": knowledge_base["advice"],
        "improvement": knowledge_base["improve resume"],
        "tip": knowledge_base["resume tips"],
        "enhance": knowledge_base["improve resume"],
        "optimize": knowledge_base["resume tips"],
        "better": knowledge_base["improve resume"],
        "keywords": knowledge_base["improve resume"],
        "action": knowledge_base["resume tips"],
        "metric": knowledge_base["resume tips"],
    }

    
    def get_response(user_query):
        """Get response with intelligent keyword matching and context awareness"""
        query = user_query.lower().strip()
        
        # Check for exact matches first
        if query in knowledge_base:
            return knowledge_base[query]
        
        if query in qa_pairs:
            return qa_pairs[query]
        
        # Advanced keyword matching with scoring
        best_match = None
        best_score = 0
        
        # Check all knowledge base entries
        for key, value in knowledge_base.items():
            # Split key into words and check matches
            key_words = key.split()
            query_words = query.split()
            
            # Calculate match score based on word overlap
            matches = sum(1 for word in query_words if any(word in kw or kw in word for kw in key_words))
            score = matches / max(len(query_words), len(key_words)) if max(len(query_words), len(key_words)) > 0 else 0
            
            if score > best_score:
                best_score = score
                best_match = value
        
        # Check QA pairs with same logic
        for key, value in qa_pairs.items():
            key_words = key.split()
            query_words = query.split()
            
            matches = sum(1 for word in query_words if any(word in kw or kw in word for kw in key_words))
            score = matches / max(len(query_words), len(key_words)) if max(len(query_words), len(key_words)) > 0 else 0
            
            if score > best_score:
                best_score = score
                best_match = value
        
        # Check for partial matches if no good match found
        if best_score < 0.3:
            for key, value in knowledge_base.items():
                if key in query or any(word in key for word in query.split()):
                    return value
            
            for key, value in qa_pairs.items():
                if key in query or any(word in key for word in query.split()):
                    return value
        
        # Return best match or default
        if best_match:
            return best_match
        
        # Fallback with suggestions
        return knowledge_base["default"]
    
    # Display chat history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    
    # Chat input
    user_input = st.chat_input("Type your question here...")
    if user_input:
        # Add user message to history
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        
        # Get response
        response = get_response(user_input)
        
        # Add assistant message to history
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        
        # Rerun to display new messages
        st.rerun()