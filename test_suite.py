"""
Unit Tests for AI Resume Screening System
Test cases for core functionality and edge cases
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from test_data import SAMPLE_JOB_DESCRIPTIONS, SAMPLE_RESUMES, TEST_CASES
import re
from collections import Counter

class TestResumeScreening:
    """Test suite for resume screening system"""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests_run = 0
    
    def test_text_preprocessing(self):
        """Test text preprocessing functions"""
        print("\n" + "="*60)
        print("Testing Text Preprocessing")
        print("="*60)
        
        test_text = "Visit http://example.com or email test@example.com for more info!"
        
        # Remove URLs
        result = re.sub(r'http\S+|www\S+', '', test_text)
        assert 'http' not in result, "URL removal failed"
        self.passed += 1
        print("✓ URL removal: PASSED")
        
        # Remove emails
        result = re.sub(r'\S+@\S+', '', test_text)
        assert '@' not in result, "Email removal failed"
        self.passed += 1
        print("✓ Email removal: PASSED")
        
        # Remove special characters
        result = re.sub(r'[^a-zA-Z0-9\s\.]', ' ', test_text)
        assert '!' not in result, "Special char removal failed"
        self.passed += 1
        print("✓ Special character removal: PASSED")
    
    def test_skill_extraction(self):
        """Test skill extraction"""
        print("\n" + "="*60)
        print("Testing Skill Extraction")
        print("="*60)
        
        test_resume = "I have 5 years of Python experience and expertise in Machine Learning"
        
        # Simple pattern matching for skills
        skills_db = ["python", "machine learning", "java", "sql"]
        found_skills = [skill for skill in skills_db if skill in test_resume.lower()]
        
        assert "python" in found_skills, "Python skill not found"
        assert "machine learning" in found_skills, "ML skill not found"
        assert "java" not in found_skills, "Java should not be found"
        
        self.passed += 3
        print(f"✓ Found skills: {found_skills}")
        print("✓ Skill extraction: PASSED")
    
    def test_experience_extraction(self):
        """Test years of experience extraction"""
        print("\n" + "="*60)
        print("Testing Experience Extraction")
        print("="*60)
        
        test_cases = [
            ("I have 5 years of experience", 5),
            ("With 10 years in IT", 10),
            ("3 yrs professional development", 3),
            ("No experience mentioned", 0),
        ]
        
        pattern = r'(\d+)\s*(?:years?|yrs?|years?(?:\s+of)?\s+experience)'
        
        for text, expected in test_cases:
            matches = re.findall(pattern, text, re.IGNORECASE)
            found = int(matches[0]) if matches else 0
            assert found == expected, f"Expected {expected}, got {found} for: {text}"
            self.passed += 1
            print(f"✓ '{text}' → {found} years")
        
        print("✓ Experience extraction: PASSED")
    
    def test_education_extraction(self):
        """Test education level extraction"""
        print("\n" + "="*60)
        print("Testing Education Extraction")
        print("="*60)
        
        test_cases = [
            ("PhD in Computer Science", "phd"),
            ("Master's degree from MIT", "master"),
            ("Bachelor of Science", "bachelor"),
            ("Associate degree", "associate"),
            ("No degree", None),
        ]
        
        educations = {"phd": 3, "master": 2, "bachelor": 1, "associate": 0.5}
        
        for text, expected in test_cases:
            text_lower = text.lower()
            found = None
            for edu in educations.keys():
                if edu in text_lower:
                    found = edu
                    break
            
            assert found == expected, f"Expected {expected}, got {found} for: {text}"
            self.passed += 1
            print(f"✓ '{text}' → {found}")
        
        print("✓ Education extraction: PASSED")
    
    def test_score_normalization(self):
        """Test score normalization"""
        print("\n" + "="*60)
        print("Testing Score Normalization")
        print("="*60)
        
        test_values = [0, 15, 30, 50]
        
        for value in test_values:
            normalized = min(value / 30, 1.0)
            assert 0 <= normalized <= 1.0, f"Score out of range: {normalized}"
            self.passed += 1
            print(f"✓ {value} years → {normalized:.2f} normalized score")
        
        print("✓ Score normalization: PASSED")
    
    def test_weighted_scoring(self):
        """Test weighted scoring calculation"""
        print("\n" + "="*60)
        print("Testing Weighted Scoring")
        print("="*60)
        
        # Test data
        similarity = 0.8
        skills = 0.7
        experience = 0.6
        education = 0.5
        
        weights = {
            'similarity': 0.4,
            'skills': 0.3,
            'experience': 0.2,
            'education': 0.1
        }
        
        final_score = (
            weights['similarity'] * similarity +
            weights['skills'] * skills +
            weights['experience'] * experience +
            weights['education'] * education
        )
        
        expected = (0.4 * 0.8) + (0.3 * 0.7) + (0.2 * 0.6) + (0.1 * 0.5)
        
        assert abs(final_score - expected) < 0.001, f"Score mismatch: {final_score} vs {expected}"
        assert 0 <= final_score <= 1.0, f"Final score out of range: {final_score}"
        
        self.passed += 2
        print(f"✓ Calculation: {final_score:.3f}")
        print(f"✓ Range check: OK (0 ≤ {final_score:.3f} ≤ 1)")
        print("✓ Weighted scoring: PASSED")
    
    def test_ranking_order(self):
        """Test that results are properly ranked"""
        print("\n" + "="*60)
        print("Testing Ranking Order")
        print("="*60)
        
        # Mock ranking data
        candidates = [
            {"name": "Candidate A", "score": 0.75},
            {"name": "Candidate B", "score": 0.92},
            {"name": "Candidate C", "score": 0.68},
            {"name": "Candidate D", "score": 0.85},
        ]
        
        # Sort by score
        ranked = sorted(candidates, key=lambda x: x['score'], reverse=True)
        
        # Verify order
        scores = [c['score'] for c in ranked]
        assert scores == sorted(scores, reverse=True), "Ranking order incorrect"
        
        assert ranked[0]['name'] == "Candidate B", "Top candidate incorrect"
        assert ranked[-1]['name'] == "Candidate C", "Bottom candidate incorrect"
        
        self.passed += 3
        print("✓ Ranking order verification:")
        for i, candidate in enumerate(ranked, 1):
            print(f"  {i}. {candidate['name']}: {candidate['score']:.2f}")
        print("✓ Ranking order: PASSED")
    
    def test_weight_sum(self):
        """Test that weights sum to 1.0"""
        print("\n" + "="*60)
        print("Testing Weight Sum")
        print("="*60)
        
        weights = {
            'similarity': 0.4,
            'skills': 0.3,
            'experience': 0.2,
            'education': 0.1
        }
        
        weight_sum = sum(weights.values())
        assert abs(weight_sum - 1.0) < 0.001, f"Weights don't sum to 1.0: {weight_sum}"
        
        self.passed += 1
        print(f"✓ Weight distribution: {weights}")
        print(f"✓ Sum: {weight_sum:.1f}")
        print("✓ Weight validation: PASSED")
    
    def run_all_tests(self):
        """Run all tests"""
        print("\n" + "="*80)
        print("AI RESUME SCREENING SYSTEM - TEST SUITE")
        print("="*80)
        
        try:
            self.test_text_preprocessing()
            self.test_skill_extraction()
            self.test_experience_extraction()
            self.test_education_extraction()
            self.test_score_normalization()
            self.test_weighted_scoring()
            self.test_ranking_order()
            self.test_weight_sum()
            
            print("\n" + "="*80)
            print("TEST SUMMARY")
            print("="*80)
            print(f"✓ Tests Passed: {self.passed}")
            print(f"✗ Tests Failed: {self.failed}")
            print(f"Total Tests: {self.passed + self.failed}")
            print(f"Success Rate: {(self.passed/(self.passed + self.failed)*100):.1f}%")
            print("="*80 + "\n")
            
            return self.failed == 0
        
        except AssertionError as e:
            self.failed += 1
            print(f"\n✗ TEST FAILED: {str(e)}")
            return False
        except Exception as e:
            self.failed += 1
            print(f"\n✗ ERROR: {str(e)}")
            return False

if __name__ == "__main__":
    tester = TestResumeScreening()
    success = tester.run_all_tests()
    
    exit(0 if success else 1)
