# System Integration Plan

## Overview
This document outlines the approach for integrating all components into a cohesive Streamlit application.

## Application Architecture

### 1. Component Structure
```mermaid
graph TD
    A[Streamlit UI] --> B[Input Handler]
    B --> C[Content Fetcher]
    C --> D[Preprocessor]
    D --> E[AI Detector]
    D --> F[Plagiarism Detector]
    E --> G[Scoring Engine]
    F --> G
    G --> H[Results Display]
```

### 2. Main Application Flow
1. User Interface (Streamlit)
2. Input Processing (Text or URL)
3. Content Retrieval (Direct text or web scraping)
4. Data Preprocessing
5. AI Detection Analysis
6. Plagiarism Detection Analysis
7. Score Calculation
8. Results Presentation

## Integration Components

### 1. Main Application Controller
```python
# app.py
import streamlit as st
from input_handler import InputHandler
from content_fetcher import ContentFetcher
from preprocessor import Preprocessor
from ai_detector import AIDetector
from plagiarism_detector import PlagiarismDetector
from scoring_engine import ScoringEngine
from results_display import ResultsDisplay

class TextAnalysisApp:
    def __init__(self):
        self.input_handler = InputHandler()
        self.content_fetcher = ContentFetcher()
        self.preprocessor = Preprocessor()
        self.ai_detector = AIDetector()
        self.plagiarism_detector = PlagiarismDetector()
        self.scoring_engine = ScoringEngine()
        self.results_display = ResultsDisplay()
    
    def run(self):
        # Initialize Streamlit UI
        st.set_page_config(page_title="AI Text Detector", layout="wide")
        st.title("AI Text Detector & Plagiarism Checker")
        
        # Handle user input
        input_type, input_data = self.input_handler.get_input()
        
        if input_data:
            # Process content
            content = self.content_fetcher.fetch_content(input_type, input_data)
            
            if content:
                # Preprocess content
                processed_content = self.preprocessor.preprocess(content)
                
                # Analyze content
                ai_results = self.ai_detector.analyze(processed_content)
                plagiarism_results = self.plagiarism_detector.analyze(content)
                
                # Calculate scores
                scores = self.scoring_engine.calculate_scores(
                    content, 
                    ai_results, 
                    plagiarism_results
                )
                
                # Display results
                self.results_display.show_results(scores, ai_results, plagiarism_results)
```

### 2. Input Handler Module
```python
# input_handler.py
import streamlit as st

class InputHandler:
    def get_input(self):
        # Create tabs for text input and URL input
        tab1, tab2 = st.tabs(["Text Input", "URL Input"])
        
        with tab1:
            text_input = st.text_area("Paste your text here:", height=300)
            if st.button("Analyze Text"):
                return "text", text_input
        
        with tab2:
            url_input = st.text_input("Enter URL:")
            if st.button("Analyze URL"):
                return "url", url_input
                
        return None, None
```

### 3. Content Fetcher Module
```python
# content_fetcher.py
import requests
from bs4 import BeautifulSoup

class ContentFetcher:
    def fetch_content(self, input_type, input_data):
        if input_type == "text":
            return input_data
        elif input_type == "url":
            return self.scrape_url(input_data)
        return None
    
    def scrape_url(self, url):
        try:
            # Implement web scraping logic
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
                
            # Extract text
            text = soup.get_text()
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return text
        except Exception as e:
            st.error(f"Error fetching URL: {str(e)}")
            return None
```

### 4. Preprocessor Module
```python
# preprocessor.py
import nltk
from nltk.tokenize import sent_tokenize
import re

class Preprocessor:
    def preprocess(self, text):
        # Clean text
        cleaned_text = self.clean_text(text)
        
        # Segment into sentences
        sentences = sent_tokenize(cleaned_text)
        
        return {
            'raw_text': text,
            'cleaned_text': cleaned_text,
            'sentences': sentences
        }
    
    def clean_text(self, text):
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters if needed
        # text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        
        return text.strip()
```

### 5. AI Detector Module
```python
# ai_detector.py
class AIDetector:
    def __init__(self):
        # Load trained model
        self.model = self.load_model()
    
    def load_model(self):
        # Load the trained AI detection model
        # This would load your custom trained model
        pass
    
    def analyze(self, processed_content):
        # Perform AI detection analysis
        # This would use your trained model to predict
        ai_probability = self.predict(processed_content['cleaned_text'])
        
        return {
            'ai_probability': ai_probability,
            'human_probability': 1 - ai_probability,
            'confidence': self.calculate_confidence(ai_probability)
        }
    
    def predict(self, text):
        # Use model to predict AI probability
        # This is a placeholder - actual implementation would use your trained model
        return 0.5  # Placeholder value
    
    def calculate_confidence(self, probability):
        # Calculate confidence based on prediction probability
        if probability < 0.3:
            return "High"
        elif probability < 0.7:
            return "Medium"
        else:
            return "Low"
```

### 6. Plagiarism Detector Module
```python
# plagiarism_detector.py
class PlagiarismDetector:
    def __init__(self):
        # Initialize plagiarism detection components
        pass
    
    def analyze(self, text):
        # Perform plagiarism detection analysis
        # This would use the algorithms developed earlier
        similarity_score = self.calculate_similarity(text)
        
        return {
            'similarity_score': similarity_score,
            'plagiarism_probability': similarity_score / 100,
            'suspicious_segments': self.identify_suspicious_segments(text)
        }
    
    def calculate_similarity(self, text):
        # Calculate similarity using TF-IDF, n-grams, etc.
        # This is a placeholder - actual implementation would use your algorithms
        return 25.0  # Placeholder value
    
    def identify_suspicious_segments(self, text):
        # Identify specific segments that are suspicious
        # This is a placeholder
        return []
```

### 7. Scoring Engine Module
```python
# scoring_engine.py
class ScoringEngine:
    def calculate_scores(self, content, ai_results, plagiarism_results):
        # Calculate human touch score
        human_touch_score = self.calculate_human_touch_score(ai_results)
        
        # Calculate plagiarism score
        plagiarism_score = self.calculate_plagiarism_score(plagiarism_results)
        
        return {
            'human_touch_score': human_touch_score,
            'plagiarism_score': plagiarism_score,
            'interpretations': self.interpret_scores(human_touch_score, plagiarism_score)
        }
    
    def calculate_human_touch_score(self, ai_results):
        # Calculate human touch score based on AI detection results
        # This would use the scoring algorithm developed earlier
        return 100 - (ai_results['ai_probability'] * 100)
    
    def calculate_plagiarism_score(self, plagiarism_results):
        # Calculate plagiarism score
        # This would use the scoring algorithm developed earlier
        return plagiarism_results['similarity_score']
    
    def interpret_scores(self, human_touch_score, plagiarism_score):
        # Provide interpretations of the scores
        return {
            'human_touch_interpretation': self.interpret_human_touch(human_touch_score),
            'plagiarism_interpretation': self.interpret_plagiarism(plagiarism_score)
        }
    
    def interpret_human_touch(self, score):
        if score >= 80:
            return "Strong human touch, highly original content"
        elif score >= 60:
            return "Moderate human touch, some original elements"
        elif score >= 40:
            return "Balanced human and AI influence"
        elif score >= 20:
            return "Significant AI influence, limited human elements"
        else:
            return "Predominantly AI-generated content"
    
    def interpret_plagiarism(self, score):
        if score <= 20:
            return "Minimal plagiarism, highly original content"
        elif score <= 40:
            return "Low plagiarism, mostly original content"
        elif score <= 60:
            return "Moderate plagiarism, some unoriginal elements"
        elif score <= 80:
            return "High plagiarism, significant copied content"
        else:
            return "Severe plagiarism, predominantly copied content"
```

### 8. Results Display Module
```python
# results_display.py
import streamlit as st

class ResultsDisplay:
    def show_results(self, scores, ai_results, plagiarism_results):
        # Display overall scores
        st.header("Analysis Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Human Touch Score")
            st.progress(scores['human_touch_score'] / 100)
            st.write(f"**{scores['human_touch_score']:.1f}/100**")
            st.write(scores['interpretations']['human_touch_interpretation'])
        
        with col2:
            st.subheader("Plagiarism Score")
            st.progress(scores['plagiarism_score'] / 100)
            st.write(f"**{scores['plagiarism_score']:.1f}/100**")
            st.write(scores['interpretations']['plagiarism_interpretation'])
        
        # Display detailed results
        st.subheader("Detailed Analysis")
        
        with st.expander("AI Detection Details"):
            st.write(f"AI Probability: {ai_results['ai_probability']:.2f}")
            st.write(f"Human Probability: {ai_results['human_probability']:.2f}")
            st.write(f"Confidence: {ai_results['confidence']}")
        
        with st.expander("Plagiarism Detection Details"):
            st.write(f"Similarity Score: {plagiarism_results['similarity_score']:.2f}")
            st.write("Suspicious Segments:")
            for segment in plagiarism_results['suspicious_segments']:
                st.write(f"- {segment}")
```

## Performance Considerations

### 1. Caching
- Cache results for previously analyzed texts
- Cache fetched URLs to avoid repeated requests
- Cache model predictions

### 2. Asynchronous Processing
- Use threading for web scraping
- Asynchronous model inference where possible

### 3. Memory Management
- Process large texts in chunks
- Clear temporary variables
- Optimize data structures

## Error Handling

### 1. Input Validation
- Check for empty inputs
- Validate URL format
- Handle special characters

### 2. Network Errors
- Handle connection timeouts
- Handle HTTP errors
- Provide user-friendly error messages

### 3. Model Errors
- Handle model loading failures
- Handle prediction errors
- Provide fallback mechanisms

## Implementation Steps

1. Create main application structure
2. Implement input handler module
3. Implement content fetcher module
4. Implement preprocessor module
5. Implement AI detector module
6. Implement plagiarism detector module
7. Implement scoring engine module
8. Implement results display module
9. Integrate all components
10. Test end-to-end workflow
11. Optimize performance
12. Add error handling
13. Document integration process

## Dependencies

- Streamlit for UI
- Requests for web scraping
- BeautifulSoup for HTML parsing
- NLTK or spaCy for text processing
- Custom trained models for AI detection
- Scikit-learn for similarity calculations
- Pandas and NumPy for data manipulation