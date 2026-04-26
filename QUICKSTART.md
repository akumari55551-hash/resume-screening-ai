# AI Resume Screening & Candidate Ranking System

## Quick Start

### Option 1: Streamlit (Recommended)
```bash
# Install dependencies
pip install -r requirements.txt

# Run Streamlit app
streamlit run app.py
```
Visit `http://localhost:8501`

### Option 2: Flask Backend API
```bash
pip install -r requirements.txt
python backend_api.py
```
API runs at `http://localhost:5000`

### Option 3: Jupyter Notebook
```bash
pip install jupyter
jupyter notebook colab_notebook.ipynb
```

### Option 4: Docker
```bash
# Build and run with Docker Compose
docker-compose up

# Or manually
docker build -t resume-screening .
docker run -p 8501:8501 resume-screening
```

## Project Structure
```
resume_ai agent/
├── app.py                    # Streamlit frontend
├── backend_api.py            # Flask REST API
├── colab_notebook.ipynb      # Jupyter notebook with analysis
├── config.py                 # Configuration settings
├── test_data.py              # Sample test data
├── test_suite.py             # Unit tests
├── setup.py                  # Installation script
├── requirements.txt          # Python dependencies
├── Dockerfile                # Docker image definition
├── docker-compose.yml        # Multi-container setup
├── README.md                 # Full documentation
└── .git/                     # Git repository
```

## Key Features
- ✅ PDF resume parsing
- ✅ NLP text preprocessing
- ✅ TF-IDF + Cosine Similarity
- ✅ 100+ skill database
- ✅ Multi-factor ranking
- ✅ Real-time analysis
- ✅ CSV export
- ✅ Interactive chatbot

## Technologies
- **Frontend**: Streamlit
- **Backend**: Flask
- **NLP**: scikit-learn, NLTK
- **Data**: pandas, NumPy
- **PDF**: PyPDF2
- **Visualization**: matplotlib, seaborn

## Documentation
See [README.md](README.md) for comprehensive documentation including:
- System architecture
- Algorithm details
- Performance evaluation
- API documentation
- Business implications
- Setup instructions

## Quick Test
```bash
python test_suite.py
```

## License
MIT License

## Support
For issues or questions, check the documentation or open an issue on GitHub.
