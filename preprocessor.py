import re
import string
import unicodedata
from collections import Counter

class Preprocessor:
    """Enhanced preprocessor with advanced text normalization and feature extraction."""
    
    def __init__(self):
        """Initialize preprocessor with configuration."""
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'must', 'can', 'shall', 'this', 'that',
            'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'
        }
    
    def preprocess(self, text):
        """
        Preprocess text for analysis.
        
        Args:
            text (str): Raw text to preprocess
            
        Returns:
            dict: Dictionary containing processed text and components
        """
        # Clean text
        cleaned_text = self._clean_text(text)
        
        # Segment into sentences
        sentences = self._segment_sentences(cleaned_text)
        
        # Tokenize into words
        words = self._tokenize_words(cleaned_text)
        
        # Calculate enhanced statistics
        stats = self._calculate_text_stats(text, sentences, words)
        
        # Extract advanced features
        advanced_features = self._extract_advanced_features(text, sentences, words)
        
        return {
            'raw_text': text,
            'cleaned_text': cleaned_text,
            'sentences': sentences,
            'words': words,
            'stats': stats,
            'advanced_features': advanced_features
        }
    
    def _clean_text(self, text):
        """
        Enhanced text cleaning and normalization.
        
        Args:
            text (str): Text to clean
            
        Returns:
            str: Cleaned text
        """
        # Normalize unicode characters
        text = unicodedata.normalize('NFKD', text)
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove excessive punctuation (more than 2 consecutive)
        text = re.sub(r'[.!?]{3,}', '...', text)
        text = re.sub(r'[,;:]{2,}', ',', text)
        
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but preserve sentence structure
        text = re.sub(r'[^\w\s\.\!\?\;\:,\-\'\"\(\)]', '', text)
        
        # Fix common spacing issues
        text = re.sub(r'\s+([.!?])', r'\1', text)  # Remove space before punctuation
        text = re.sub(r'([.!?])([a-zA-Z])', r'\1 \2', text)  # Add space after punctuation
        
        return text.strip()
    
    def _segment_sentences(self, text):
        """
        Segment text into sentences.
        
        Args:
            text (str): Text to segment
            
        Returns:
            list: List of sentences
        """
        # Simple sentence splitting
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def _tokenize_words(self, text):
        """
        Tokenize text into words.
        
        Args:
            text (str): Text to tokenize
            
        Returns:
            list: List of words
        """
        # Simple word splitting
        words = text.split()
        return [w for w in words if w not in string.punctuation and w]
    
    def _calculate_text_stats(self, raw_text, sentences, words):
        """
        Calculate basic text statistics.
        
        Args:
            raw_text (str): Original text
            sentences (list): List of sentences
            words (list): List of words
            
        Returns:
            dict: Dictionary of text statistics
        """
        # Basic counts
        char_count = len(raw_text)
        sentence_count = len(sentences)
        word_count = len(words)
        
        # Average sentence length
        avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0
        
        # Average word length
        avg_word_length = sum(len(w) for w in words) / word_count if word_count > 0 else 0
        
        # Type-token ratio (vocabulary richness)
        unique_words = len(set(words))
        type_token_ratio = unique_words / word_count if word_count > 0 else 0
        
        # Additional advanced statistics
        longest_sentence = max(len(s.split()) for s in sentences) if sentences else 0
        shortest_sentence = min(len(s.split()) for s in sentences) if sentences else 0
        
        # Calculate readability metrics
        flesch_score = self._calculate_flesch_score(sentences, words)
        
        # Punctuation analysis
        punctuation_count = sum(1 for char in raw_text if char in string.punctuation)
        punctuation_ratio = punctuation_count / char_count if char_count > 0 else 0
        
        return {
            'char_count': char_count,
            'sentence_count': sentence_count,
            'word_count': word_count,
            'avg_sentence_length': avg_sentence_length,
            'avg_word_length': avg_word_length,
            'unique_words': unique_words,
            'type_token_ratio': type_token_ratio,
            'longest_sentence': longest_sentence,
            'shortest_sentence': shortest_sentence,
            'sentence_length_variance': self._calculate_sentence_variance(sentences),
            'flesch_reading_score': flesch_score,
            'punctuation_count': punctuation_count,
            'punctuation_ratio': punctuation_ratio
        }
    
    def _calculate_sentence_variance(self, sentences):
        """
        Calculate variance in sentence lengths.
        
        Args:
            sentences (list): List of sentences
            
        Returns:
            float: Sentence length variance
        """
        if len(sentences) < 2:
            return 0
        
        lengths = [len(s.split()) for s in sentences]
        mean_length = sum(lengths) / len(lengths)
        variance = sum((length - mean_length) ** 2 for length in lengths) / len(lengths)
        
        return variance
    
    def _calculate_flesch_score(self, sentences, words):
        """
        Calculate a simplified Flesch reading ease score.
        
        Args:
            sentences (list): List of sentences
            words (list): List of words
            
        Returns:
            float: Simplified Flesch score
        """
        if not sentences or not words:
            return 0
        
        avg_sentence_length = len(words) / len(sentences)
        avg_syllables = sum(self._count_syllables(word) for word in words) / len(words)
        
        # Simplified Flesch formula
        flesch_score = 206.835 - (1.015 * avg_sentence_length) - (84.6 * avg_syllables)
        
        return max(0, min(100, flesch_score))
    
    def _count_syllables(self, word):
        """
        Estimate syllable count in a word.
        
        Args:
            word (str): Word to count syllables for
            
        Returns:
            int: Estimated syllable count
        """
        word = word.lower()
        vowels = 'aeiouy'
        syllable_count = 0
        previous_was_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not previous_was_vowel:
                syllable_count += 1
            previous_was_vowel = is_vowel
        
        # Handle silent 'e'
        if word.endswith('e') and syllable_count > 1:
            syllable_count -= 1
        
        return max(1, syllable_count)
    
    def _extract_advanced_features(self, text, sentences, words):
        """
        Extract advanced linguistic features from text.
        
        Args:
            text (str): Original text
            sentences (list): List of sentences
            words (list): List of words
            
        Returns:
            dict: Advanced features
        """
        features = {}
        
        # Lexical features
        features['word_frequency_distribution'] = self._analyze_word_frequency(words)
        features['complexity_metrics'] = self._calculate_complexity_metrics(sentences, words)
        
        # Stylistic features
        features['sentence_structure'] = self._analyze_sentence_structure(sentences)
        features['punctuation_patterns'] = self._analyze_punctuation_patterns(text)
        
        return features
    
    def _analyze_word_frequency(self, words):
        """
        Analyze word frequency distribution.
        
        Args:
            words (list): List of words
            
        Returns:
            dict: Word frequency analysis
        """
        if not words:
            return {'top_words': [], 'frequency_distribution': 'uniform'}
        
        word_counts = Counter(words)
        total_words = len(words)
        
        # Get top 5 most frequent words (excluding stop words)
        content_words = [word for word in words if word.lower() not in self.stop_words]
        if content_words:
            content_counts = Counter(content_words)
            top_words = content_counts.most_common(5)
        else:
            top_words = word_counts.most_common(5)
        
        # Calculate frequency distribution pattern
        if len(word_counts) == total_words:
            distribution = 'uniform'  # All words appear once
        elif word_counts.most_common(1)[0][1] > total_words * 0.1:
            distribution = 'concentrated'  # High concentration in few words
        else:
            distribution = 'distributed'  # More evenly distributed
        
        return {
            'top_words': top_words,
            'frequency_distribution': distribution,
            'unique_word_ratio': len(word_counts) / total_words
        }
    
    def _calculate_complexity_metrics(self, sentences, words):
        """
        Calculate text complexity metrics.
        
        Args:
            sentences (list): List of sentences
            words (list): List of words
            
        Returns:
            dict: Complexity metrics
        """
        if not sentences or not words:
            return {'avg_word_complexity': 0, 'sentence_complexity': 'simple'}
        
        # Word complexity (based on length)
        avg_word_length = sum(len(word) for word in words) / len(words)
        long_words = sum(1 for word in words if len(word) > 6)
        long_word_ratio = long_words / len(words)
        
        # Sentence complexity
        avg_sentence_length = len(words) / len(sentences)
        if avg_sentence_length < 10:
            sentence_complexity = 'simple'
        elif avg_sentence_length < 20:
            sentence_complexity = 'moderate'
        else:
            sentence_complexity = 'complex'
        
        return {
            'avg_word_length': avg_word_length,
            'long_word_ratio': long_word_ratio,
            'avg_sentence_length': avg_sentence_length,
            'sentence_complexity': sentence_complexity
        }
    
    def _analyze_sentence_structure(self, sentences):
        """
        Analyze sentence structure patterns.
        
        Args:
            sentences (list): List of sentences
            
        Returns:
            dict: Sentence structure analysis
        """
        if not sentences:
            return {'structure_variety': 0}
        
        # Structure variety (coefficient of variation)
        lengths = [len(s.split()) for s in sentences]
        if len(set(lengths)) == 1:
            structure_variety = 0
        else:
            mean_length = sum(lengths) / len(lengths)
            variance = sum((l - mean_length) ** 2 for l in lengths) / len(lengths)
            structure_variety = (variance ** 0.5) / mean_length if mean_length > 0 else 0
        
        return {
            'structure_variety': structure_variety,
            'sentence_count': len(sentences)
        }
    
    def _analyze_punctuation_patterns(self, text):
        """
        Analyze punctuation usage patterns.
        
        Args:
            text (str): Original text
            
        Returns:
            dict: Punctuation analysis
        """
        punctuation_counts = {
            'periods': text.count('.'),
            'commas': text.count(','),
            'questions': text.count('?'),
            'exclamations': text.count('!')
        }
        
        total_punctuation = sum(punctuation_counts.values())
        
        if total_punctuation == 0:
            return {'pattern': 'minimal', 'diversity': 0}
        
        # Calculate punctuation diversity
        diversity = len([count for count in punctuation_counts.values() if count > 0])
        
        # Determine pattern
        if punctuation_counts['periods'] > total_punctuation * 0.8:
            pattern = 'simple'
        elif punctuation_counts['commas'] > total_punctuation * 0.3:
            pattern = 'complex'
        else:
            pattern = 'varied'
        
        return {
            'pattern': pattern,
            'diversity': diversity
        }