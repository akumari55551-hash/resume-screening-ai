"""
Setup and Installation Script
"""

import os
import sys
import subprocess

def install_dependencies():
    """Install required Python packages"""
    print("Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("✓ Dependencies installed successfully")

def download_nltk_data():
    """Download required NLTK data"""
    print("Downloading NLTK data...")
    import nltk
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    print("✓ NLTK data downloaded successfully")

def create_sample_data_dir():
    """Create directories for sample data"""
    os.makedirs('sample_data', exist_ok=True)
    os.makedirs('results', exist_ok=True)
    print("✓ Created data directories")

def verify_installation():
    """Verify all components are installed"""
    print("\nVerifying installation...")
    
    try:
        import streamlit
        print("✓ Streamlit")
        
        import flask
        print("✓ Flask")
        
        import sklearn
        print("✓ scikit-learn")
        
        import pandas
        print("✓ pandas")
        
        import PyPDF2
        print("✓ PyPDF2")
        
        import nltk
        print("✓ NLTK")
        
        print("\n✅ All components verified successfully!")
        return True
        
    except ImportError as e:
        print(f"\n❌ Verification failed: {e}")
        return False

def main():
    """Main setup function"""
    print("="*60)
    print("AI Resume Screening System - Setup")
    print("="*60)
    
    try:
        install_dependencies()
        download_nltk_data()
        create_sample_data_dir()
        
        if verify_installation():
            print("\n" + "="*60)
            print("Setup Complete! 🚀")
            print("="*60)
            print("\nNext steps:")
            print("1. Run Streamlit: streamlit run app.py")
            print("2. Or run Flask API: python backend_api.py")
            print("3. See README.md for detailed usage instructions")
            print("="*60)
            return 0
        else:
            return 1
            
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
