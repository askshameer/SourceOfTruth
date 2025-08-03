# Scoring Algorithms Design

## Overview
This document outlines the approach for developing scoring algorithms for human touch and plagiarism detection.

## Human Touch Scoring Algorithm

### 1. Scoring Criteria
The human touch score (0-100) will be based on multiple factors:

- **Linguistic Complexity** (25% weight):
  - Sentence structure variety
  - Vocabulary richness (type-token ratio)
  - Use of figurative language
  - Grammatical sophistication

- **Creativity and Originality** (25% weight):
  - Unique expressions and metaphors
  - Original ideas and perspectives
  - Personal anecdotes or experiences
  - Unpredictable word choices

- **Emotional Expression** (20% weight):
  - Personal tone and voice
  - Subjective elements
  - Emotional language
  - First-person perspective

- **Idiosyncrasies** (15% weight):
  - Writing quirks and habits
  - Personal style markers
  - Informal expressions
  - Typographical preferences

- **AI Detection Model Output** (15% weight):
  - Confidence score from AI detection model
  - Perplexity measures
  - Pattern analysis results

### 2. Implementation
```python
class HumanTouchScorer:
    def __init__(self):
        self.weights = {
            'linguistic_complexity': 0.25,
            'creativity': 0.25,
            'emotional_expression': 0.20,
            'idiosyncrasies': 0.15,
            'ai_detection': 0.15
        }
    
    def calculate_linguistic_complexity(self, text):
        # Calculate sentence structure variety
        # Calculate vocabulary richness
        # Calculate figurative language usage
        # Return normalized score (0-100)
        pass
    
    def calculate_creativity(self, text):
        # Calculate unique expressions
        # Calculate original ideas
        # Calculate unpredictable word choices
        # Return normalized score (0-100)
        pass
    
    def calculate_emotional_expression(self, text):
        # Calculate personal tone
        # Calculate subjective elements
        # Calculate emotional language
        # Return normalized score (0-100)
        pass
    
    def calculate_idiosyncrasies(self, text):
        # Calculate writing quirks
        # Calculate personal style markers
        # Return normalized score (0-100)
        pass
    
    def calculate_human_touch_score(self, text, ai_detection_score=None):
        # Calculate all component scores
        linguistic_score = self.calculate_linguistic_complexity(text)
        creativity_score = self.calculate_creativity(text)
        emotional_score = self.calculate_emotional_expression(text)
        idiosyncrasy_score = self.calculate_idiosyncrasies(text)
        
        # Use AI detection score if provided
        ai_score = ai_detection_score if ai_detection_score is not None else 50
        
        # Calculate weighted average
        human_touch_score = (
            linguistic_score * self.weights['linguistic_complexity'] +
            creativity_score * self.weights['creativity'] +
            emotional_score * self.weights['emotional_expression'] +
            idiosyncrasy_score * self.weights['idiosyncrasies'] +
            ai_score * self.weights['ai_detection']
        )
        
        return human_touch_score
```

## Plagiarism Scoring Algorithm

### 1. Scoring Criteria
The plagiarism score (0-100) will be based on:

- **Exact Matches** (40% weight):
  - Identical text segments
  - Copied sentences or paragraphs

- **Paraphrased Content** (35% weight):
  - Semantically similar content with different wording
  - Reworded passages without attribution

- **Source Attribution** (15% weight):
  - Missing citations for factual claims
  - Unattributed quotes or references

- **Overall Text Similarity** (10% weight):
  - General similarity to existing content
  - Low originality score

### 2. Implementation
```python
class PlagiarismScorer:
    def __init__(self):
        self.weights = {
            'exact_matches': 0.40,
            'paraphrased_content': 0.35,
            'source_attribution': 0.15,
            'overall_similarity': 0.10
        }
    
    def calculate_exact_matches(self, text, reference_corpus):
        # Calculate percentage of text that exactly matches references
        # Return normalized score (0-100)
        pass
    
    def calculate_paraphrased_content(self, text, reference_corpus):
        # Calculate semantic similarity to references
        # Identify paraphrased segments
        # Return normalized score (0-100)
        pass
    
    def calculate_source_attribution(self, text):
        # Check for citations and references
        # Identify factual claims without attribution
        # Return normalized score (0-100)
        pass
    
    def calculate_overall_similarity(self, text, reference_corpus):
        # Calculate overall similarity to reference corpus
        # Return normalized score (0-100)
        pass
    
    def calculate_plagiarism_score(self, text, reference_corpus):
        # Calculate all component scores
        exact_matches_score = self.calculate_exact_matches(text, reference_corpus)
        paraphrased_score = self.calculate_paraphrased_content(text, reference_corpus)
        attribution_score = self.calculate_source_attribution(text)
        similarity_score = self.calculate_overall_similarity(text, reference_corpus)
        
        # Invert attribution score (lower attribution issues = higher score)
        attribution_score = 100 - attribution_score
        
        # Calculate weighted average
        plagiarism_score = (
            exact_matches_score * self.weights['exact_matches'] +
            paraphrased_score * self.weights['paraphrased_content'] +
            attribution_score * self.weights['source_attribution'] +
            similarity_score * self.weights['overall_similarity']
        )
        
        return plagiarism_score
```

## Score Interpretation

### 1. Human Touch Score Interpretation
- **80-100**: Strong human touch, highly original content
- **60-79**: Moderate human touch, some original elements
- **40-59**: Balanced human and AI influence
- **20-39**: Significant AI influence, limited human elements
- **0-19**: Predominantly AI-generated content

### 2. Plagiarism Score Interpretation
- **0-20**: Minimal plagiarism, highly original content
- **21-40**: Low plagiarism, mostly original content
- **41-60**: Moderate plagiarism, some unoriginal elements
- **61-80**: High plagiarism, significant copied content
- **81-100**: Severe plagiarism, predominantly copied content

## Visualization Components

### 1. Progress Bars
- Horizontal progress bars for each score
- Color coding (green=good, yellow=moderate, red=poor)
- Numerical display of scores

### 2. Detailed Breakdown
- Component scores for each metric
- Visual indicators for areas of concern
- Recommendations for improvement

## Thresholds and Confidence Intervals

### 1. Confidence Levels
- High confidence: Scores with low variance
- Medium confidence: Scores with moderate variance
- Low confidence: Scores with high variance or insufficient data

### 2. Minimum Text Requirements
- Minimum character count for reliable scoring
- Handling of very short texts
- Segment-based analysis for long texts

## Implementation Steps

1. Implement human touch scoring components
2. Implement plagiarism scoring components
3. Create scoring aggregation functions
4. Define score interpretation guidelines
5. Implement visualization components
6. Test scoring algorithms with sample texts
7. Fine-tune weights and thresholds
8. Document scoring methodology
9. Create user-friendly score explanations
10. Optimize performance for real-time scoring

## Dependencies

- NLTK or spaCy for linguistic analysis
- Text statistics libraries
- Custom AI detection model outputs
- Plagiarism detection algorithms
- Data visualization libraries (matplotlib, plotly)