"""
Sample Test Data & Test Cases for AI Resume Screening System
Contains realistic sample data for testing and demonstration purposes
"""

# Sample Job Descriptions
SAMPLE_JOB_DESCRIPTIONS = {
    "senior_data_scientist": """
    Position: Senior Data Scientist
    Company: Tech Innovation Corp
    Location: San Francisco, CA
    
    About the Role:
    We are seeking an experienced Senior Data Scientist to lead our AI and Machine Learning initiatives.
    You will work with cross-functional teams to develop predictive models and drive data-driven decision making.
    
    Must-Have Skills:
    - Python (5+ years professional experience)
    - SQL and relational databases
    - Machine Learning and statistical modeling
    - Data Analysis and visualization
    - AWS or cloud computing experience
    - Docker containerization
    - TensorFlow or PyTorch
    
    Nice-to-Have:
    - Deep Learning expertise
    - API development and REST
    - Git and version control
    - Apache Spark and big data technologies
    - NLP (Natural Language Processing)
    - Computer Vision
    - Project leadership experience
    
    Requirements:
    - Bachelor's degree in Computer Science, Mathematics, Statistics, or related field
    - 6+ years of professional experience in data science
    - Masters degree preferred
    - Strong problem-solving skills
    - Excellent communication abilities
    - Experience with agile development
    - Published research or Kaggle competitions (plus)
    """,
    
    "full_stack_engineer": """
    Position: Full Stack Engineer
    Company: WebTech Solutions
    Location: Remote
    
    Requirements:
    - 3+ years web development experience
    - JavaScript/TypeScript proficiency
    - React or Vue.js
    - Node.js backend development
    - SQL and NoSQL databases
    - RESTful API design
    - HTML, CSS, responsive design
    - Git version control
    - Problem-solving and communication skills
    
    Nice-to-Have:
    - AWS or GCP experience
    - Docker and containerization
    - CI/CD pipelines
    - GraphQL
    - Testing frameworks
    - Agile/SCRUM
    - Python or Go
    
    Education:
    - Bachelor's degree in Computer Science or related field
    """,
    
    "devops_engineer": """
    Position: DevOps Engineer
    Company: CloudServices Inc
    Location: New York, NY
    
    Core Responsibilities:
    - Infrastructure automation and management
    - CI/CD pipeline development
    - Container orchestration
    - Monitoring and logging
    
    Required Skills:
    - Linux/Unix system administration
    - Docker containerization (3+ years)
    - Kubernetes orchestration
    - AWS or Azure cloud services
    - Python scripting
    - Terraform infrastructure-as-code
    - Jenkins or GitLab CI
    - Git and version control
    
    Preferred Skills:
    - 5+ years DevOps experience
    - Multiple cloud platforms
    - Microservices architecture
    - Ansible automation
    - Prometheus monitoring
    - ELK stack
    - Go programming language
    - Distributed systems knowledge
    """
}

# Sample Resumes (Text Content)
SAMPLE_RESUMES = {
    "candidate_1_ds_senior": """
    JOHN DOE
    Senior Machine Learning Engineer
    john.doe@email.com | (555) 123-4567 | linkedin.com/in/johndoe
    San Francisco, CA
    
    PROFESSIONAL SUMMARY
    Experienced Senior Machine Learning Engineer with 7 years of professional experience
    in data science, machine learning, and AI. Proven track record of developing and deploying
    production ML models that have generated significant business value.
    
    CORE COMPETENCIES
    - Python, SQL, Machine Learning, Deep Learning, TensorFlow, PyTorch
    - Data Analysis & Visualization (Matplotlib, Seaborn, Tableau)
    - AWS (EC2, S3, SageMaker, Lambda)
    - Docker, Kubernetes, CI/CD pipelines
    - Statistical Modeling, Feature Engineering, Model Optimization
    - Apache Spark, Hadoop, ETL pipelines
    - RESTful APIs, Microservices Architecture
    - Git, JIRA, Agile development
    
    PROFESSIONAL EXPERIENCE
    
    Senior ML Engineer | DataScienceCorp | San Francisco, CA (2021 - Present)
    - Led cross-functional team of 5 data scientists in developing customer churn prediction model
    - Implemented machine learning pipeline using TensorFlow, reducing inference time by 60%
    - Deployed models to AWS using Docker and Kubernetes, serving 1M+ predictions/day
    - Achieved 94% accuracy on binary classification task (previous model: 87%)
    - Mentored 3 junior engineers on ML best practices and Python development
    - Published research on feature engineering techniques (citations: 120+)
    
    Machine Learning Engineer | TechStartup | SF Bay Area (2019 - 2021)
    - Developed end-to-end ML pipeline using Python, SQL, and Apache Spark
    - Built real-time recommendation engine using collaborative filtering
    - Conducted A/B testing and statistical analysis to validate model improvements
    - Implemented data preprocessing and feature engineering using Pandas and NumPy
    - Collaborated with backend team to deploy models as REST APIs using Flask
    
    Data Scientist | Analytics Inc | San Jose (2017 - 2019)
    - Performed exploratory data analysis on large datasets (10GB+)
    - Created visualization dashboards using Tableau and Python
    - Developed statistical models for business forecasting
    - Participated in Kaggle competitions (Top 10% ranking)
    
    EDUCATION
    Bachelor of Science in Computer Science
    University of California, Berkeley | 2017
    
    CERTIFICATIONS & TRAINING
    - AWS Certified Machine Learning Specialty (2022)
    - Deep Learning Specialization, Coursera (2021)
    - Advanced Python for Data Science, Udacity (2020)
    
    PUBLICATIONS & PROJECTS
    - "Feature Engineering in Time Series: A Comparative Analysis" (2022)
    - Kaggle: Rank 487/50,000 in Titanic Survival Prediction
    - GitHub: 2K+ stars on open-source ML projects
    """,
    
    "candidate_2_ds_phd": """
    DR. ALICE CHEN
    Machine Learning Researcher & Ph.D.
    alice.chen@university.edu | (555) 987-6543 | linkedin.com/in/alicechen
    Boston, MA
    
    ACADEMIC BACKGROUND
    PhD in Computer Science (Specialization: Machine Learning & AI)
    Massachusetts Institute of Technology | 2019
    
    Master of Science in Mathematics
    Stanford University | 2016
    
    Bachelor of Science in Physics & Computer Science
    California Institute of Technology | 2014
    
    RESEARCH INTERESTS
    Deep Learning, Computer Vision, Neural Architecture Search, Transfer Learning, NLP
    
    PROFESSIONAL EXPERIENCE
    
    Research Scientist | AI Labs (2019 - Present)
    - Conducted cutting-edge research in deep learning and computer vision
    - Published 8 papers in top-tier conferences (CVPR, ICCV, NeurIPS)
    - Developed novel neural network architectures using TensorFlow and PyTorch
    - Achieved state-of-the-art performance on ImageNet (95.2% accuracy)
    - Managed research team of 4 PhD students and 2 postdocs
    - Secured $2M in research funding from NSF and DARPA
    
    Postdoctoral Fellow | Stanford AI Lab (2018-2019)
    - Collaborated on transformer-based models for NLP tasks
    - Implemented distributed training using PyTorch and NVIDIA GPU clusters
    - Mentored undergraduate research projects
    
    TECHNICAL SKILLS
    Programming: Python, C++, CUDA
    ML/DL Frameworks: TensorFlow, PyTorch, Keras, JAX
    Tools: Git, Docker, Kubernetes, AWS, SLURM
    Specializations: Computer Vision, NLP, Deep Learning, Transfer Learning
    
    PUBLICATIONS (Selected)
    - Chen et al. "Efficient Transformers: A Survey" (2022) - 1200+ citations
    - Chen et al. "Novel CNN Architecture for Medical Imaging" (2021)
    - 12 papers published in peer-reviewed venues
    
    AWARDS & HONORS
    - NSF Graduate Research Fellowship (2016-2019)
    - Best Paper Award, AI Conference (2021)
    - Highlighted Researcher, Nature Machine Intelligence (2022)
    """,
    
    "candidate_3_fullstack": """
    JANE SMITH
    Full Stack Developer
    jane.smith@email.com | (555) 234-5678 | github.com/janesmith
    New York, NY
    
    PROFESSIONAL SUMMARY
    Creative and detail-oriented Full Stack Developer with 4 years of experience building
    responsive web applications and REST APIs. Passionate about clean code and user experience.
    
    TECHNICAL SKILLS
    Frontend: JavaScript, TypeScript, React, Vue.js, HTML5, CSS3, SCSS
    Backend: Node.js, Express, Python, SQL, REST APIs
    Databases: PostgreSQL, MongoDB, Redis
    Tools & Technologies: Git, GitHub, npm, webpack, Docker
    Development Practices: Agile, SCRUM, TDD, CI/CD, Responsive Design
    
    PROFESSIONAL EXPERIENCE
    
    Senior Frontend Developer | WebDesignStudio (2022 - Present)
    - Architected and developed React applications serving 500K+ monthly users
    - Implemented TypeScript for improved code reliability and developer experience
    - Led code reviews and mentored 2 junior developers
    - Optimized website performance (Time to Interactive: 2.3s → 1.1s)
    - Implemented automated testing with Jest and Cypress (95%+ coverage)
    
    Full Stack Developer | StartupWeb (2020 - 2022)
    - Developed end-to-end web applications with React and Node.js/Express backend
    - Designed and implemented RESTful APIs for mobile and web clients
    - Worked with PostgreSQL for database design and optimization
    - Collaborated with UI/UX designers to implement pixel-perfect designs
    - Implemented authentication and authorization systems (JWT, OAuth2)
    
    Junior Web Developer | FreelanceWork (2020)
    - Built responsive websites using HTML, CSS, and JavaScript
    - Assisted with backend Python development
    - Participated in code reviews and learning initiatives
    
    PROJECTS & PORTFOLIO
    - E-commerce Platform: Built full-stack Vue.js + Node.js platform (30K users)
    - SaaS Dashboard: React + TypeScript web application with real-time data
    - Open Source Contributions: Active in popular JavaScript projects
    
    EDUCATION
    Bootcamp Certificate - Full Stack Web Development
    General Assembly | 2020
    
    Bachelor's Degree - Information Technology
    State University | 2018
    
    CERTIFICATIONS
    - AWS Certified Cloud Practitioner (2022)
    - JavaScript Mastery, Udemy (2021)
    """,
    
    "candidate_4_devops": """
    BOB JOHNSON
    DevOps & Infrastructure Engineer
    bob.johnson@email.com | (555) 345-6789 | linkedin.com/in/bobjohnson
    Seattle, WA
    
    PROFESSIONAL SUMMARY
    Experienced DevOps Engineer with 6 years of hands-on experience in cloud infrastructure,
    containerization, and CI/CD pipeline development. Skilled in automating deployment processes
    and ensuring system reliability at scale.
    
    CORE COMPETENCIES
    Cloud Platforms: AWS (EC2, S3, RDS, Lambda, CloudFormation), Azure, GCP basics
    Containerization: Docker, Kubernetes, Docker Compose, Helm charts
    Infrastructure & Automation: Terraform, Ansible, CloudFormation, scripting
    CI/CD Tools: Jenkins, GitLab CI, GitHub Actions, ArgoCD
    Programming: Python, Bash/Shell scripting, some Go
    Monitoring & Logging: Prometheus, Grafana, ELK Stack, DataDog
    Databases: PostgreSQL, MySQL, MongoDB, RDS management
    Other: Linux/Unix administration, Git, JIRA
    
    PROFESSIONAL EXPERIENCE
    
    Senior DevOps Engineer | CloudServices Inc (2021 - Present)
    - Architected and managed Kubernetes clusters hosting 50+ microservices
    - Implemented Infrastructure-as-Code using Terraform (AWS: 200+ resources)
    - Designed and maintained CI/CD pipelines using GitLab CI (60+ deployments/day)
    - Reduced infrastructure costs by 40% through optimization and spot instances
    - Implemented comprehensive monitoring and alerting using Prometheus/Grafana
    - Led on-call rotation and incident response (99.99% uptime SLA)
    - Mentored team of 3 junior DevOps engineers
    
    DevOps Engineer | TechCorp (2018 - 2021)
    - Containerized legacy monolithic applications using Docker
    - Set up and maintained Kubernetes clusters for production workloads
    - Implemented automated backup and disaster recovery procedures
    - Created Python scripts for infrastructure automation and monitoring
    - Managed RDS databases and implemented replication strategy
    - Set up ELK stack for centralized logging (1TB+ logs daily)
    
    Systems Administrator | IT Solutions (2017 - 2018)
    - Managed on-premise Linux servers and network infrastructure
    - Performed system administration and troubleshooting
    - Created shell scripts for routine maintenance tasks
    
    EDUCATION
    Bachelor of Science in Information Systems
    University of Washington | 2017
    
    CERTIFICATIONS
    - AWS Certified Solutions Architect - Professional (2022)
    - Certified Kubernetes Administrator (CKA) (2021)
    - Docker Certified Associate (2020)
    
    ACHIEVEMENTS
    - Reduced deployment time from 2 hours to 15 minutes (8x improvement)
    - Achieved 99.99% system uptime for mission-critical services
    - Mentored 3 engineers who were promoted
    """
}

# Test Cases
TEST_CASES = [
    {
        "name": "Test 1: Senior Data Scientist Position",
        "job_description": SAMPLE_JOB_DESCRIPTIONS["senior_data_scientist"],
        "resumes": {
            "John Doe": SAMPLE_RESUMES["candidate_1_ds_senior"],
            "Dr. Alice Chen": SAMPLE_RESUMES["candidate_2_ds_phd"],
            "Jane Smith": SAMPLE_RESUMES["candidate_3_fullstack"],
            "Bob Johnson": SAMPLE_RESUMES["candidate_4_devops"]
        },
        "expected_top_candidate": "John Doe or Dr. Alice Chen",
        "expected_score_range": (0.65, 0.85)
    },
    {
        "name": "Test 2: Full Stack Engineer Position",
        "job_description": SAMPLE_JOB_DESCRIPTIONS["full_stack_engineer"],
        "resumes": {
            "Jane Smith": SAMPLE_RESUMES["candidate_3_fullstack"],
            "John Doe": SAMPLE_RESUMES["candidate_1_ds_senior"],
            "Bob Johnson": SAMPLE_RESUMES["candidate_4_devops"],
            "Dr. Alice Chen": SAMPLE_RESUMES["candidate_2_ds_phd"]
        },
        "expected_top_candidate": "Jane Smith",
        "expected_score_range": (0.60, 0.80)
    },
    {
        "name": "Test 3: DevOps Engineer Position",
        "job_description": SAMPLE_JOB_DESCRIPTIONS["devops_engineer"],
        "resumes": {
            "Bob Johnson": SAMPLE_RESUMES["candidate_4_devops"],
            "John Doe": SAMPLE_RESUMES["candidate_1_ds_senior"],
            "Jane Smith": SAMPLE_RESUMES["candidate_3_fullstack"],
            "Dr. Alice Chen": SAMPLE_RESUMES["candidate_2_ds_phd"]
        },
        "expected_top_candidate": "Bob Johnson",
        "expected_score_range": (0.65, 0.85)
    }
]

if __name__ == "__main__":
    print("Sample Test Data Loaded Successfully")
    print(f"Available Job Descriptions: {len(SAMPLE_JOB_DESCRIPTIONS)}")
    print(f"Available Resumes: {len(SAMPLE_RESUMES)}")
    print(f"Test Cases: {len(TEST_CASES)}")
