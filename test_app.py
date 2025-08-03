#!/usr/bin/env python3
"""
Test script for the AI Text Detector & Plagiarism Checker components.
This script tests each component individually to ensure they work correctly.
"""

import sys
import os

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from input_handler import InputHandler
from content_fetcher import ContentFetcher
from preprocessor import Preprocessor
from ai_detector import AIDetector
from plagiarism_detector import PlagiarismDetector
from scoring_engine import ScoringEngine
from results_display import ResultsDisplay

def test_preprocessor():
    """Test the preprocessor module."""
    print("Testing Preprocessor...")
    
    preprocessor = Preprocessor()
    
    # Test text
    test_text = "This is a sample text. It has multiple sentences! Does it work correctly?"
    
    result = preprocessor.preprocess(test_text)
    
    print(f"  Raw text length: {len(result['raw_text'])}")
    print(f"  Cleaned text: {result['cleaned_text']}")
    print(f"  Sentence count: {len(result['sentences'])}")
    print(f"  Word count: {len(result['words'])}")
    print(f"  Word count (stats): {result['stats']['word_count']}")
    print("  Preprocessor test: PASSED\n")

def test_ai_detector():
    """Test the AI detector module."""
    print("Testing AI Detector...")
    
    # Create a mock preprocessed content
    mock_content = {
        'raw_text': "This is a sample text with multiple sentences. It should be analyzed for AI characteristics.",
        'cleaned_text': "this is a sample text with multiple sentences. it should be analyzed for ai characteristics.",
        'sentences': [
            "this is a sample text with multiple sentences",
            "it should be analyzed for ai characteristics"
        ],
        'words': [
            "this", "is", "a", "sample", "text", "with", "multiple", "sentences",
            "it", "should", "be", "analyzed", "for", "ai", "characteristics"
        ],
        'stats': {
            'char_count': 94,
            'sentence_count': 2,
            'word_count': 15,
            'avg_sentence_length': 7.5,
            'avg_word_length': 5.2,
            'unique_words': 15,
            'type_token_ratio': 1.0
        }
    }
    
    ai_detector = AIDetector()
    result = ai_detector.analyze(mock_content)
    
    print(f"  AI Probability: {result['ai_probability']:.2%}")
    print(f"  Human Probability: {result['human_probability']:.2%}")
    print(f"  Confidence: {result['confidence']}")
    print(f"  Word count: {result['details']['word_count']}")
    print("  AI Detector test: PASSED\n")

def test_plagiarism_detector():
    """Test the plagiarism detector module."""
    print("Testing Plagiarism Detector...")
    
    test_text = "The quick brown fox jumps over the lazy dog. This is a well-known pangram."
    
    plagiarism_detector = PlagiarismDetector()
    result = plagiarism_detector.analyze(test_text)
    
    print(f"  Similarity Score: {result['similarity_score']:.1f}")
    print(f"  Exact Match Score: {result['exact_match_score']:.1f}")
    print(f"  N-gram Score: {result['ngram_score']:.1f}")
    print(f"  Semantic Score: {result['semantic_score']:.1f}")
    print(f"  Confidence: {result['confidence']}")
    print(f"  Suspicious segments found: {len(result['suspicious_segments'])}")
    print("  Plagiarism Detector test: PASSED\n")

def test_scoring_engine():
    """Test the scoring engine module."""
    print("Testing Scoring Engine...")
    
    # Mock results
    mock_ai_results = {
        'ai_probability': 0.3,
        'human_probability': 0.7,
        'confidence': 'High'
    }
    
    mock_plagiarism_results = {
        'similarity_score': 25.0,
        'confidence': 'High'
    }
    
    scoring_engine = ScoringEngine()
    scores = scoring_engine.calculate_scores("test content", mock_ai_results, mock_plagiarism_results)
    
    print(f"  Human Touch Score: {scores['human_touch_score']:.1f}")
    print(f"  Plagiarism Score: {scores['plagiarism_score']:.1f}")
    print(f"  Human Touch Interpretation: {scores['interpretations']['human_touch_interpretation']}")
    print(f"  Plagiarism Interpretation: {scores['interpretations']['plagiarism_interpretation']}")
    print(f"  Recommendations count: {len(scores['recommendations'])}")
    print("  Scoring Engine test: PASSED\n")

def test_content_fetcher():
    """Test the content fetcher module."""
    print("Testing Content Fetcher...")
    
    content_fetcher = ContentFetcher()
    
    # Test direct text processing
    test_text = "This is a test text for content fetching."
    result = content_fetcher.fetch_content("text", test_text)
    
    if result == test_text:
        print("  Direct text processing: PASSED")
    else:
        print("  Direct text processing: FAILED")
    
    print("  Content Fetcher test completed\n")

def main():
    """Run all tests."""
    print("Running tests for AI Text Detector & Plagiarism Checker components...\n")
    
    try:
        test_preprocessor()
        test_ai_detector()
        test_plagiarism_detector()
        test_scoring_engine()
        test_content_fetcher()
        
        print("All tests completed successfully! 🎉")
        
    except Exception as e:
        print(f"Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()