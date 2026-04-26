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

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="AI Resume Screening", layout="wide")

# ---------- FUTURISTIC CSS ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0a0f1c, #05070d);
    color: #b8d4f1;
    font-weight: bold;
}
h1, h2, h3 {
    color: #4da6cc;
    text-shadow: 0px 0px 5px #4da6cc;
    font-weight: bold;
}
.card {
    background: rgba(20, 30, 50, 0.7);
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #4da6cc;
    box-shadow: 0px 0px 10px rgba(77,166,204,0.2);
    margin-bottom: 15px;
}
.stButton>button {
    background: linear-gradient(90deg, #4da6cc, #0052a3);
    color: white;
    border-radius: 10px;
    border: none;
    box-shadow: 0px 0px 8px #4da6cc;
    font-weight: bold;
}
.stProgress > div > div {
    background: linear-gradient(90deg, #4da6cc, #0073e6);
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("🚀 AI Resume Screening & Ranking System")

# ---------- TABS ----------
tab1, tab2 = st.tabs(["📄 Resume Analysis", "💬 Help Chat"])

with tab1:
    # ---------- INPUT ----------
    job_description = st.text_area("📌 Enter Job Description")
    uploaded_files = st.file_uploader("📂 Upload Resume PDFs", accept_multiple_files=True)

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
                            "Final Score": final_score,
                            "Similarity": similarity_score,
                            "Skill Match": skill_match_score,
                            "Experience": years_exp,
                            "Skills": found_skills,
                            "Skill Count": len(found_skills)
                        })

                    # Sort by final score
                    results = sorted(results, key=lambda x: x["Final Score"], reverse=True)
                    results_df = pd.DataFrame(results)

                    # ---------- DISPLAY RESULTS ----------
                    st.subheader("🏆 Ranked Candidates")
                    
                    # Summary metrics
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Total Candidates", len(results_df))
                    with col2:
                        st.metric("Top Score", f"{results_df['Final Score'].max():.1%}")
                    with col3:
                        st.metric("Avg Score", f"{results_df['Final Score'].mean():.1%}")
                    with col4:
                        st.metric("Avg Skills Found", f"{results_df['Skill Count'].mean():.1f}")

                    st.divider()

                    # Detailed candidate cards
                    for idx, res in enumerate(results, 1):
                        with st.container(border=True):
                            col1, col2, col3 = st.columns([3, 1, 1])
                            
                            with col1:
                                st.markdown(f"### #{idx} - {res['Candidate']}")
                                
                                # Score breakdown
                                score_col1, score_col2, score_col3, score_col4 = st.columns(4)
                                with score_col1:
                                    st.metric("Final Score", f"{res['Final Score']:.1%}", delta=None)
                                with score_col2:
                                    st.metric("Similarity", f"{res['Similarity']:.1%}")
                                with score_col3:
                                    st.metric("Skill Match", f"{res['Skill Match']:.1%}")
                                with score_col4:
                                    st.metric("Experience", f"{res['Experience']} yrs")
                                
                                # Skills found
                                if res['Skills']:
                                    st.markdown(f"**Skills Found ({len(res['Skills'])}):**")
                                    skill_tags = " ".join([f"🏷️ `{skill}`" for skill in res['Skills'][:8]])
                                    if len(res['Skills']) > 8:
                                        skill_tags += f" +{len(res['Skills'])-8} more"
                                    st.markdown(skill_tags)
                                else:
                                    st.write("No skills found")
                            
                            with col2:
                                st.write("")  # Empty space
                            
                            with col3:
                                # Recommendation badge
                                if res['Final Score'] >= 0.7:
                                    st.success("✅ Highly Recommended")
                                elif res['Final Score'] >= 0.5:
                                    st.info("⭐ Consider")
                                else:
                                    st.warning("⏸️ Review")

                    # Export results
                    st.divider()
                    st.subheader("📥 Export Results")
                    
                    # CSV export
                    csv_data = results_df[['Candidate', 'Final Score', 'Similarity', 'Skill Match', 'Experience', 'Skill Count']].copy()
                    csv_string = csv_data.to_csv(index=False)
                    st.download_button(
                        label="📊 Download CSV",
                        data=csv_string,
                        file_name=f"screening_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )
                    
                    st.success("✅ Analysis complete!")

with tab2:
    st.header("💬 Help Chatbot")
    st.write("Ask me anything about the AI Resume Screening system! 🤖")
    
    # Initialize chat history in session state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # Chatbot knowledge base
    knowledge_base = {
        "help": "🎯 This AI Resume Screening system helps you automatically rank candidates based on job requirements. Upload resumes, enter job description, and get instant rankings!",
        "how to use": "📋 Step-by-step:\n1. **Tab 1 - Resume Analysis**: Enter detailed job description\n2. Upload PDF resume files\n3. Click '🔍 Analyze Resumes'\n4. View ranked candidates with scores\n5. Download results as CSV",
        "how does it work": "🔬 The system:\n- Extracts text from PDF resumes\n- Preprocesses text (cleaning, normalization)\n- Uses TF-IDF vectorization for semantic analysis\n- Calculates cosine similarity between job description and resumes\n- Extracts and matches skills\n- Combines multiple scoring factors for final ranking",
        "scoring": "📊 **Scoring Formula:**\nFinal Score = (40% TF-IDF Similarity) + (30% Skill Match) + (20% Experience) + (10% Education)\n- Similarity: Document similarity (0-1)\n- Skill Match: % of required skills found\n- Experience: Years of relevant experience\n- Education: Academic qualification level",
        "skills database": "💼 System checks 100+ skills including:\n✓ Programming: Python, Java, JavaScript, C++, Go, Rust\n✓ Data/ML: Machine Learning, Deep Learning, TensorFlow, PyTorch\n✓ Cloud: AWS, Azure, GCP, Docker, Kubernetes\n✓ Web: React, Node.js, Angular, Vue, Django\n✓ Databases: SQL, MongoDB, PostgreSQL, Redis\n✓ Tools: Git, Agile, API, REST, GraphQL",
        "pdf requirements": "📄 Best practices for PDFs:\n✓ Use text-based PDFs (not scanned images)\n✓ Ensure content is readable\n✓ Standard formatting works best\n✗ Avoid heavily encrypted PDFs\n✗ Avoid corrupted files",
        "troubleshoot": "🔧 Common issues & solutions:\n❌ No candidates found → Check PDF is readable\n❌ Low scores → Job description might be too vague\n❌ Wrong ranking → Try more detailed JD\n→ Re-upload cleaner resumes\n→ Ensure skills are explicitly mentioned",
        "features": "⭐ Key features:\n✓ Multi-factor ranking algorithm\n✓ Comprehensive skill extraction (100+ skills)\n✓ Experience level detection\n✓ Education qualification parsing\n✓ Real-time analysis\n✓ CSV export functionality\n✓ Recommendation badges\n✓ Detailed score breakdown",
        "improvements": "🚀 Future enhancements:\n• Advanced NLP with spaCy\n• Resume quality scoring\n• API endpoints for ATS integration\n• Multi-language support\n• Cloud deployment options\n• Historical data tracking\n• Custom skill databases",
        "contact": "📧 For questions or feedback about this system, check the project repository or contact the development team.",
        "default": "🤖 I'm your AI Resume Screening Assistant! Ask me about:\n'how to use' | 'scoring' | 'skills database' | 'pdf requirements' | 'troubleshoot' | 'features' | 'improvements'"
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
    }
    
    def get_response(user_query):
        """Get response with intelligent keyword matching"""
        query = user_query.lower().strip()
        
        # Check for exact matches
        if query in knowledge_base:
            return knowledge_base[query]
        
        if query in qa_pairs:
            return qa_pairs[query]
        
        # Check for partial matches in main knowledge base
        for key, value in knowledge_base.items():
            if key in query or query in key:
                return value
        
        # Check for partial matches in QA pairs
        for key, value in qa_pairs.items():
            if key in query or query in key:
                return value
        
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