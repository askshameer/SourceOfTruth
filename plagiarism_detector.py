import random
import re
from collections import Counter
import math
import hashlib
from difflib import SequenceMatcher

class PlagiarismDetector:
    """Detects plagiarism in text by comparing against expanded reference content using advanced algorithms."""
    
    def __init__(self):
        """Initialize the plagiarism detector with expanded reference corpus."""
        self.reference_texts = self._build_reference_corpus()
        self.fingerprint_cache = {}  # Cache for document fingerprints
        self.common_phrases = self._build_common_phrases()
    
    def analyze(self, text):
        """
        Analyze text for plagiarism.
        
        Args:
            text (str): Text to analyze for plagiarism
            
        Returns:
            dict: Plagiarism detection results
        """
        # Calculate similarity scores using multiple methods
        exact_match_score = self._calculate_exact_matches(text)
        ngram_score = self._calculate_ngram_similarity(text)
        semantic_score = self._calculate_semantic_similarity(text)
        
        # Calculate additional advanced metrics
        fuzzy_match_score = self._calculate_fuzzy_matching(text)
        fingerprint_score = self._calculate_fingerprint_similarity(text)
        
        # Combine scores with enhanced weighting
        weights = {
            'exact_matches': 0.25,
            'ngram_similarity': 0.20,
            'semantic_similarity': 0.20,
            'fuzzy_matching': 0.20,
            'fingerprint_similarity': 0.15
        }
        
        overall_score = (
            exact_match_score * weights['exact_matches'] +
            ngram_score * weights['ngram_similarity'] +
            semantic_score * weights['semantic_similarity'] +
            fuzzy_match_score * weights['fuzzy_matching'] +
            fingerprint_score * weights['fingerprint_similarity']
        )
        
        # Identify suspicious segments
        suspicious_segments = self._identify_suspicious_segments(text)
        
        return {
            'similarity_score': overall_score,
            'exact_match_score': exact_match_score,
            'ngram_score': ngram_score,
            'semantic_score': semantic_score,
            'fuzzy_match_score': fuzzy_match_score,
            'fingerprint_score': fingerprint_score,
            'suspicious_segments': suspicious_segments,
            'confidence': self._calculate_confidence(text, overall_score),
            'detailed_analysis': self._get_detailed_analysis(text)
        }
    
    def _calculate_exact_matches(self, text):
        """
        Calculate exact match similarity with reference texts.
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: Exact match similarity score (0-100)
        """
        text_lower = text.lower()
        max_similarity = 0
        
        for ref_text in self.reference_texts:
            ref_lower = ref_text.lower()
            
            # Calculate overlap in characters
            common_chars = len(set(text_lower) & set(ref_lower))
            total_chars = len(set(text_lower) | set(ref_lower))
            
            if total_chars > 0:
                similarity = (common_chars / total_chars) * 100
                max_similarity = max(max_similarity, similarity)
        
        return max_similarity
    
    def _calculate_ngram_similarity(self, text):
        """
        Calculate n-gram based similarity with reference texts.
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: N-gram similarity score (0-100)
        """
        # Generate trigrams for input text
        text_trigrams = self._get_ngrams(text.lower(), 3)
        
        if not text_trigrams:
            return 0
        
        max_similarity = 0
        
        for ref_text in self.reference_texts:
            ref_trigrams = self._get_ngrams(ref_text.lower(), 3)
            
            if not ref_trigrams:
                continue
            
            # Calculate Jaccard similarity
            intersection = len(set(text_trigrams) & set(ref_trigrams))
            union = len(set(text_trigrams) | set(ref_trigrams))
            
            if union > 0:
                similarity = (intersection / union) * 100
                max_similarity = max(max_similarity, similarity)
        
        return max_similarity
    
    def _get_ngrams(self, text, n):
        """
        Generate n-grams from text.
        
        Args:
            text (str): Text to process
            n (int): Size of n-grams
            
        Returns:
            list: List of n-grams
        """
        # Simple word-based n-grams
        words = re.findall(r'\b\w+\b', text)
        return [tuple(words[i:i+n]) for i in range(len(words)-n+1)]
    
    def _calculate_semantic_similarity(self, text):
        """
        Calculate semantic similarity with reference texts.
        This is a simplified implementation.
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: Semantic similarity score (0-100)
        """
        # In a real implementation, this would use embeddings
        # For this prototype, we'll use keyword overlap as a proxy
        
        text_words = set(re.findall(r'\b\w+\b', text.lower()))
        max_similarity = 0
        
        for ref_text in self.reference_texts:
            ref_words = set(re.findall(r'\b\w+\b', ref_text.lower()))
            
            # Calculate keyword overlap
            common_words = len(text_words & ref_words)
            total_words = len(text_words | ref_words)
            
            if total_words > 0:
                similarity = (common_words / total_words) * 100
                max_similarity = max(max_similarity, similarity)
        
        return max_similarity
    
    def _identify_suspicious_segments(self, text):
        """
        Identify suspicious segments in text.
        
        Args:
            text (str): Text to analyze
            
        Returns:
            list: List of suspicious text segments
        """
        # Simple approach: look for segments that match reference texts
        sentences = re.split(r'[.!?]+', text)
        suspicious = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 10:  # Skip very short sentences
                continue
                
            # Check if sentence is similar to any reference
            for ref_text in self.reference_texts:
                if self._is_similar(sentence, ref_text):
                    suspicious.append(sentence)
                    break
        
        return suspicious
    
    def _is_similar(self, text1, text2, threshold=0.7):
        """
        Check if two texts are similar.
        
        Args:
            text1 (str): First text
            text2 (str): Second text
            threshold (float): Similarity threshold (0-1)
            
        Returns:
            bool: True if texts are similar, False otherwise
        """
        words1 = set(re.findall(r'\b\w+\b', text1.lower()))
        words2 = set(re.findall(r'\b\w+\b', text2.lower()))
        
        if not words1 or not words2:
            return False
            
        common = len(words1 & words2)
        total = len(words1 | words2)
        
        return (common / total) >= threshold
    
    def _calculate_confidence(self, text, score):
        """
        Calculate confidence in plagiarism detection result.
        
        Args:
            text (str): Text that was analyzed
            score (float): Plagiarism score
            
        Returns:
            str: Confidence level ("High", "Medium", "Low")
        """
        word_count = len(re.findall(r'\b\w+\b', text))
        
        # Enhanced confidence calculation
        if word_count < 20:
            base_confidence = "Low"
        elif word_count < 100:
            base_confidence = "Medium"
        else:
            base_confidence = "High"
        
        # Adjust based on score consistency
        if score > 80 or score < 10:
            if base_confidence == "Low":
                return "Medium"
            elif base_confidence == "Medium":
                return "High"
        
        return base_confidence
    
    def _build_reference_corpus(self):
        """
        Build an expanded reference corpus for plagiarism detection.
        
        Returns:
            list: Expanded list of reference texts
        """
        # Expanded reference corpus with more diverse content
        return [
            # Literature and classics
            "The quick brown fox jumps over the lazy dog. This is a common sentence used for testing.",
            "To be or not to be, that is the question. This famous quote is from Shakespeare's Hamlet.",
            "In the beginning, God created the heavens and the earth. This is the first sentence of the Bible.",
            "It was the best of times, it was the worst of times. This opening line is from Dickens' A Tale of Two Cities.",
            "Call me Ishmael. This is the famous opening line of Moby Dick by Herman Melville.",
            "All animals are equal, but some animals are more equal than others. This is from Orwell's Animal Farm.",
            "It is a truth universally acknowledged that a single man in possession of a good fortune must be in want of a wife.",
            "I am an invisible man. This is the opening line of Ralph Ellison's Invisible Man.",
            "Where now? Who now? When now? These are the opening words of Samuel Beckett's trilogy.",
            "The sky above the port was the color of television, tuned to a dead channel. This is from Gibson's Neuromancer.",
            
            # Academic and scientific content
            "The scientific method is a systematic approach to understanding the natural world through observation and experimentation.",
            "Climate change refers to long-term shifts in global temperatures and weather patterns due to human activities.",
            "Artificial intelligence is a branch of computer science that aims to create machines capable of intelligent behavior.",
            "The theory of evolution by natural selection explains how species change over time through genetic variation.",
            "Machine learning algorithms can identify patterns in large datasets to make predictions about new data.",
            "Quantum mechanics describes the behavior of matter and energy at the atomic and subatomic level.",
            "The human brain contains approximately 86 billion neurons connected by trillions of synapses.",
            "DNA serves as the blueprint for all living organisms, containing genetic instructions for development.",
            "The Internet has revolutionized communication and information sharing across the globe.",
            "Renewable energy sources like solar and wind power offer sustainable alternatives to fossil fuels.",
            
            # News and journalism
            "Breaking news reports indicate significant developments in international relations and diplomacy.",
            "Economic indicators suggest fluctuations in market conditions affecting global trade patterns.",
            "Technology companies continue to innovate in areas such as artificial intelligence and biotechnology.",
            "Environmental activists call for stronger measures to protect endangered species and ecosystems.",
            "Healthcare professionals emphasize the importance of preventive medicine and public health initiatives.",
            "Educational reforms aim to improve student outcomes and prepare learners for future challenges.",
            "Social media platforms face increasing scrutiny over privacy concerns and content moderation policies.",
            "Political leaders debate policy proposals addressing infrastructure, taxation, and social welfare programs.",
            "Cultural events and artistic expressions reflect diverse perspectives and creative traditions.",
            "Sports competitions showcase athletic excellence and promote international cooperation and understanding.",
            
            # Business and economics
            "Market analysis reveals trends in consumer behavior and purchasing decisions across different demographics.",
            "Corporate governance principles guide decision-making processes in modern business organizations.",
            "Supply chain management involves coordinating resources and logistics to deliver products efficiently.",
            "Financial planning requires careful consideration of risk management and investment strategies.",
            "Innovation drives competitive advantage in rapidly evolving technological landscapes and markets.",
            "Globalization has created interconnected economies with complex trade relationships and dependencies.",
            "Entrepreneurship involves identifying opportunities and creating value through new ventures and initiatives.",
            "Customer service excellence remains a key differentiator in competitive business environments.",
            "Data analytics provides insights that inform strategic planning and operational improvements.",
            "Sustainable business practices integrate environmental and social considerations into corporate strategies.",
            
            # Technology and computing
            "Software development methodologies emphasize iterative processes and collaborative team approaches.",
            "Cybersecurity measures protect digital assets from threats and vulnerabilities in networked systems.",
            "Cloud computing platforms provide scalable infrastructure and services for modern applications.",
            "Database management systems organize and store information for efficient retrieval and analysis.",
            "User experience design focuses on creating intuitive and accessible interfaces for digital products.",
            "Network protocols enable communication between devices across local and wide area networks.",
            "Programming languages offer different paradigms and tools for solving computational problems.",
            "Information systems integrate technology and business processes to support organizational objectives.",
            "Digital transformation initiatives modernize operations and create new value propositions for customers.",
            "Emerging technologies like blockchain and IoT present opportunities and challenges for society."
        ]
    
    def _build_common_phrases(self):
        """
        Build a database of common phrases that might indicate plagiarism.
        
        Returns:
            set: Set of common phrases to check against
        """
        return {
            "in conclusion", "to summarize", "in summary", "as a result",
            "for example", "for instance", "such as", "in other words",
            "on the other hand", "however", "nevertheless", "furthermore",
            "moreover", "in addition", "first of all", "last but not least",
            "it is important to note", "it should be noted", "according to",
            "research shows", "studies indicate", "experts believe",
            "in recent years", "over the past decade", "throughout history"
        }
    
    def _calculate_fuzzy_matching(self, text):
        """
        Calculate fuzzy string matching similarity with reference texts.
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: Fuzzy matching similarity score (0-100)
        """
        max_similarity = 0
        text_normalized = self._normalize_for_comparison(text)
        
        for ref_text in self.reference_texts:
            ref_normalized = self._normalize_for_comparison(ref_text)
            
            # Use SequenceMatcher for fuzzy matching
            similarity = SequenceMatcher(None, text_normalized, ref_normalized).ratio()
            max_similarity = max(max_similarity, similarity * 100)
            
            # Also check sentence-level fuzzy matching
            text_sentences = re.split(r'[.!?]+', text_normalized)
            ref_sentences = re.split(r'[.!?]+', ref_normalized)
            
            for text_sent in text_sentences:
                if len(text_sent.strip()) < 10:
                    continue
                for ref_sent in ref_sentences:
                    if len(ref_sent.strip()) < 10:
                        continue
                    sent_similarity = SequenceMatcher(None, text_sent.strip(), ref_sent.strip()).ratio()
                    max_similarity = max(max_similarity, sent_similarity * 100)
        
        return max_similarity
    
    def _calculate_fingerprint_similarity(self, text):
        """
        Calculate document fingerprint similarity using hash-based methods.
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: Fingerprint similarity score (0-100)
        """
        text_fingerprint = self._generate_fingerprint(text)
        max_similarity = 0
        
        for ref_text in self.reference_texts:
            ref_fingerprint = self._generate_fingerprint(ref_text)
            
            # Calculate Jaccard similarity of fingerprints
            intersection = len(text_fingerprint & ref_fingerprint)
            union = len(text_fingerprint | ref_fingerprint)
            
            if union > 0:
                similarity = (intersection / union) * 100
                max_similarity = max(max_similarity, similarity)
        
        return max_similarity
    
    def _generate_fingerprint(self, text):
        """
        Generate a fingerprint (set of hashes) for a document.
        
        Args:
            text (str): Text to fingerprint
            
        Returns:
            set: Set of hash values representing the document
        """
        # Use k-grams with hashing for fingerprinting
        k = 5  # Size of k-grams
        words = re.findall(r'\\b\\w+\\b', text.lower())
        
        fingerprint = set()
        for i in range(len(words) - k + 1):
            kgram = ' '.join(words[i:i+k])
            hash_value = hashlib.md5(kgram.encode()).hexdigest()[:8]
            fingerprint.add(hash_value)
        
        return fingerprint
    
    def _normalize_for_comparison(self, text):
        """
        Normalize text for better comparison accuracy.
        
        Args:
            text (str): Text to normalize
            
        Returns:
            str: Normalized text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove extra whitespace
        text = re.sub(r'\\s+', ' ', text)
        
        # Remove punctuation for fuzzy matching
        text = re.sub(r'[^\\w\\s]', '', text)
        
        # Remove common stop words for better matching
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were'}
        words = text.split()
        filtered_words = [word for word in words if word not in stop_words]
        
        return ' '.join(filtered_words)
    
    def _get_detailed_analysis(self, text):
        """
        Provide detailed analysis of the plagiarism detection results.
        
        Args:
            text (str): Text that was analyzed
            
        Returns:
            dict: Detailed analysis information
        """
        word_count = len(re.findall(r'\\b\\w+\\b', text))
        sentence_count = len([s for s in re.split(r'[.!?]+', text) if s.strip()])
        
        # Check for common phrase usage
        common_phrase_count = 0
        for phrase in self.common_phrases:
            if phrase.lower() in text.lower():
                common_phrase_count += 1
        
        # Calculate text uniqueness indicators
        unique_words = len(set(re.findall(r'\\b\\w+\\b', text.lower())))
        lexical_diversity = unique_words / word_count if word_count > 0 else 0
        
        return {
            'word_count': word_count,
            'sentence_count': sentence_count,
            'unique_words': unique_words,
            'lexical_diversity': round(lexical_diversity, 3),
            'common_phrases_found': common_phrase_count,
            'text_length_assessment': self._assess_text_length_for_analysis(word_count),
            'originality_indicators': self._assess_originality_indicators(text)
        }
    
    def _assess_text_length_for_analysis(self, word_count):
        """
        Assess if text length is adequate for plagiarism analysis.
        
        Args:
            word_count (int): Number of words in text
            
        Returns:
            str: Assessment of text length adequacy
        """
        if word_count < 50:
            return "Too short for reliable plagiarism detection"
        elif word_count < 200:
            return "Adequate for basic plagiarism detection"
        elif word_count < 500:
            return "Good length for comprehensive analysis"
        else:
            return "Excellent length for detailed plagiarism detection"
    
    def _assess_originality_indicators(self, text):
        """
        Assess indicators of text originality.
        
        Args:
            text (str): Text to assess
            
        Returns:
            list: List of originality indicators found
        """
        indicators = []
        
        # Check for personal pronouns (indicates personal writing)
        if re.search(r'\\b(I|my|me|mine|myself|we|our|us)\\b', text, re.IGNORECASE):
            indicators.append("Contains personal pronouns")
        
        # Check for specific examples or anecdotes
        if re.search(r'\\b(for example|for instance|in my experience|when I)\\b', text, re.IGNORECASE):
            indicators.append("Contains specific examples or personal anecdotes")
        
        # Check for informal language
        if re.search(r"\\b(don't|won't|can't|isn't|aren't)\\b", text, re.IGNORECASE):
            indicators.append("Uses informal contractions")
        
        # Check for questions (indicates engagement)
        if re.search(r'\\?', text):
            indicators.append("Contains questions or queries")
        
        # Check for creative or unusual word combinations
        words = re.findall(r'\\b\\w+\\b', text.lower())
        if len(set(words)) / len(words) > 0.7 if words else False:
            indicators.append("High lexical diversity suggests originality")
        
        if not indicators:
            indicators.append("Limited originality indicators found")
        
        return indicators