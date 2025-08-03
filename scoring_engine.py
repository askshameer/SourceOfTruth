class ScoringEngine:
    """Calculates human touch and plagiarism scores with enhanced confidence metrics."""
    
    def __init__(self):
        """Initialize scoring engine with enhanced parameters."""
        self.confidence_weights = {
            'text_length': 0.3,
            'score_consistency': 0.25,
            'feature_diversity': 0.25,
            'analysis_depth': 0.2
        }
    
    def calculate_scores(self, content, ai_results, plagiarism_results):
        """
        Calculate human touch and plagiarism scores.
        
        Args:
            content (str): Original content that was analyzed
            ai_results (dict): Results from AI detection analysis
            plagiarism_results (dict): Results from plagiarism detection analysis
            
        Returns:
            dict: Calculated scores and interpretations
        """
        # Calculate human touch score (0-100)
        # Higher score means more human-like characteristics
        human_touch_score = self._calculate_human_touch_score(ai_results)
        
        # Calculate plagiarism score (0-100)
        # Higher score means more plagiarism detected
        plagiarism_score = self._calculate_plagiarism_score(plagiarism_results)
        
        # Calculate enhanced confidence metrics
        overall_confidence = self._calculate_overall_confidence(
            content, ai_results, plagiarism_results, human_touch_score, plagiarism_score
        )
        
        # Generate risk assessment
        risk_assessment = self._assess_risks(human_touch_score, plagiarism_score)
        
        return {
            'human_touch_score': human_touch_score,
            'plagiarism_score': plagiarism_score,
            'overall_confidence': overall_confidence,
            'risk_assessment': risk_assessment,
            'interpretations': self._interpret_scores(human_touch_score, plagiarism_score),
            'recommendations': self._generate_recommendations(human_touch_score, plagiarism_score),
            'detailed_metrics': self._get_detailed_metrics(ai_results, plagiarism_results)
        }
    
    def _calculate_human_touch_score(self, ai_results):
        """
        Calculate human touch score based on AI detection results.
        
        Args:
            ai_results (dict): Results from AI detection analysis
            
        Returns:
            float: Human touch score (0-100)
        """
        # Human touch score is inversely related to AI probability
        # If AI probability is high, human touch score is low
        ai_probability = ai_results['ai_probability']
        
        # Convert AI probability to human touch score
        human_touch_score = (1 - ai_probability) * 100
        
        # Enhanced confidence-based adjustment
        confidence = ai_results['confidence']
        confidence_multiplier = self._get_confidence_multiplier(confidence)
        
        # Apply confidence adjustment with dynamic baseline
        if confidence == "Low":
            baseline = 20  # Higher baseline for low confidence
            human_touch_score = human_touch_score * confidence_multiplier + baseline
        elif confidence == "Medium":
            baseline = 10
            human_touch_score = human_touch_score * confidence_multiplier + baseline
        else:  # High confidence
            human_touch_score = human_touch_score * confidence_multiplier
        
        # Consider advanced metrics if available
        if 'advanced_metrics' in ai_results:
            advanced = ai_results['advanced_metrics']
            
            # Adjust based on human indicators
            if advanced.get('human_indicators', 0) > 0.5:
                human_touch_score += 10
            
            # Adjust based on burstiness (more human-like variation)
            if advanced.get('burstiness_score', 0) > 0.6:
                human_touch_score += 5
        
        # Ensure score is within bounds
        return max(0, min(100, human_touch_score))
    
    def _calculate_plagiarism_score(self, plagiarism_results):
        """
        Calculate plagiarism score based on plagiarism detection results.
        
        Args:
            plagiarism_results (dict): Results from plagiarism detection analysis
            
        Returns:
            float: Plagiarism score (0-100)
        """
        # Use the overall similarity score as the plagiarism score
        similarity_score = plagiarism_results['similarity_score']
        
        # Enhanced confidence-based adjustment
        confidence = plagiarism_results['confidence']
        confidence_multiplier = self._get_confidence_multiplier(confidence)
        
        # Apply confidence adjustment
        similarity_score = similarity_score * confidence_multiplier
        
        # Consider additional plagiarism metrics if available
        if 'detailed_analysis' in plagiarism_results:
            analysis = plagiarism_results['detailed_analysis']
            
            # Boost score if many common phrases found
            common_phrases = analysis.get('common_phrases_found', 0)
            if common_phrases > 3:
                similarity_score += min(15, common_phrases * 2)
            
            # Reduce score for high originality indicators
            originality_indicators = analysis.get('originality_indicators', [])
            if len(originality_indicators) > 2:
                similarity_score = max(0, similarity_score - 10)
        
        # Ensure score is within bounds
        return max(0, min(100, similarity_score))
    
    def _interpret_scores(self, human_touch_score, plagiarism_score):
        """
        Provide interpretations of the calculated scores.
        
        Args:
            human_touch_score (float): Human touch score (0-100)
            plagiarism_score (float): Plagiarism score (0-100)
            
        Returns:
            dict: Interpretations of both scores
        """
        return {
            'human_touch_interpretation': self._interpret_human_touch(human_touch_score),
            'plagiarism_interpretation': self._interpret_plagiarism(plagiarism_score)
        }
    
    def _interpret_human_touch(self, score):
        """
        Interpret human touch score.
        
        Args:
            score (float): Human touch score (0-100)
            
        Returns:
            str: Interpretation of the score
        """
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
    
    def _interpret_plagiarism(self, score):
        """
        Interpret plagiarism score.
        
        Args:
            score (float): Plagiarism score (0-100)
            
        Returns:
            str: Interpretation of the score
        """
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
    
    def _generate_recommendations(self, human_touch_score, plagiarism_score):
        """
        Generate recommendations based on scores.
        
        Args:
            human_touch_score (float): Human touch score (0-100)
            plagiarism_score (float): Plagiarism score (0-100)
            
        Returns:
            list: List of recommendations
        """
        recommendations = []
        
        # Recommendations for improving human touch
        if human_touch_score < 40:
            recommendations.extend([
                "Add more personal experiences and anecdotes",
                "Use more varied sentence structures",
                "Incorporate unique metaphors and expressions",
                "Include emotional and subjective language"
            ])
        elif human_touch_score < 60:
            recommendations.extend([
                "Vary your sentence lengths more",
                "Add more creative expressions",
                "Include personal perspectives"
            ])
        
        # Recommendations for reducing plagiarism
        if plagiarism_score > 60:
            recommendations.extend([
                "Paraphrase content in your own words",
                "Add proper citations for referenced material",
                "Include more original analysis and insights",
                "Use quotation marks for direct quotes"
            ])
        elif plagiarism_score > 40:
            recommendations.extend([
                "Ensure all sources are properly cited",
                "Add more original commentary",
                "Check for unintentional copying"
            ])
        
        # Add general quality recommendations
        if human_touch_score > 70 and plagiarism_score < 30:
            recommendations.append("Excellent work! Your content shows strong originality and human creativity")
        elif human_touch_score > 50 and plagiarism_score < 50:
            recommendations.append("Good quality content with room for improvement in originality")
        
        # Add specific technical recommendations
        if human_touch_score < 30:
            recommendations.append("Consider adding more personal insights and varied writing styles")
        
        if plagiarism_score > 70:
            recommendations.append("High similarity detected - ensure all sources are properly attributed")
        
        if len(recommendations) == 0:
            recommendations.append("Your content shows good balance of originality and quality")
        
        return recommendations
    
    def _get_confidence_multiplier(self, confidence):
        """
        Get confidence multiplier for score adjustments.
        
        Args:
            confidence (str): Confidence level
            
        Returns:
            float: Multiplier for confidence adjustment
        """
        multipliers = {
            "Low": 0.7,
            "Medium": 0.85,
            "High": 1.0
        }
        return multipliers.get(confidence, 0.8)
    
    def _calculate_overall_confidence(self, content, ai_results, plagiarism_results, 
                                    human_touch_score, plagiarism_score):
        """
        Calculate overall confidence in the analysis results.
        
        Args:
            content (str): Original content
            ai_results (dict): AI detection results
            plagiarism_results (dict): Plagiarism detection results
            human_touch_score (float): Calculated human touch score
            plagiarism_score (float): Calculated plagiarism score
            
        Returns:
            dict: Overall confidence assessment
        """
        confidence_factors = {}
        
        # Text length factor
        word_count = len(content.split())
        if word_count >= 500:
            text_length_conf = 1.0
        elif word_count >= 200:
            text_length_conf = 0.8
        elif word_count >= 50:
            text_length_conf = 0.6
        else:
            text_length_conf = 0.3
        
        confidence_factors['text_length'] = text_length_conf
        
        # Score consistency factor (how consistent are the different metrics)
        ai_conf_map = {"High": 1.0, "Medium": 0.7, "Low": 0.4}
        plag_conf_map = {"High": 1.0, "Medium": 0.7, "Low": 0.4}
        
        ai_confidence_val = ai_conf_map.get(ai_results.get('confidence', 'Low'), 0.4)
        plag_confidence_val = plag_conf_map.get(plagiarism_results.get('confidence', 'Low'), 0.4)
        
        score_consistency = (ai_confidence_val + plag_confidence_val) / 2
        confidence_factors['score_consistency'] = score_consistency
        
        # Feature diversity factor (how many different metrics were used)
        feature_count = 0
        if 'advanced_metrics' in ai_results:
            feature_count += len([k for k, v in ai_results['advanced_metrics'].items() if v is not None])
        
        if 'detailed_analysis' in plagiarism_results:
            feature_count += len([k for k, v in plagiarism_results['detailed_analysis'].items() if v is not None])
        
        feature_diversity = min(1.0, feature_count / 10)  # Normalize to max of 10 features
        confidence_factors['feature_diversity'] = feature_diversity
        
        # Analysis depth factor
        has_advanced_ai = 'advanced_metrics' in ai_results
        has_detailed_plag = 'detailed_analysis' in plagiarism_results
        analysis_depth = (int(has_advanced_ai) + int(has_detailed_plag)) / 2
        confidence_factors['analysis_depth'] = analysis_depth
        
        # Calculate weighted overall confidence
        overall_confidence = sum(
            factor * self.confidence_weights[name] 
            for name, factor in confidence_factors.items()
        )
        
        # Convert to categorical confidence
        if overall_confidence >= 0.8:
            confidence_level = "High"
        elif overall_confidence >= 0.6:
            confidence_level = "Medium"
        else:
            confidence_level = "Low"
        
        return {
            'level': confidence_level,
            'score': round(overall_confidence, 3),
            'factors': confidence_factors,
            'explanation': self._explain_confidence(confidence_level, confidence_factors)
        }
    
    def _explain_confidence(self, level, factors):
        """
        Provide explanation for confidence level.
        
        Args:
            level (str): Confidence level
            factors (dict): Confidence factors
            
        Returns:
            str: Explanation of confidence level
        """
        explanations = []
        
        if factors['text_length'] < 0.5:
            explanations.append("limited text length")
        if factors['score_consistency'] < 0.6:
            explanations.append("inconsistent metric scores")
        if factors['feature_diversity'] < 0.5:
            explanations.append("limited feature analysis")
        if factors['analysis_depth'] < 0.7:
            explanations.append("basic analysis depth")
        
        if not explanations:
            return f"Analysis confidence is {level.lower()} based on comprehensive metrics"
        else:
            return f"Analysis confidence is {level.lower()} due to: {', '.join(explanations)}"
    
    def _assess_risks(self, human_touch_score, plagiarism_score):
        """
        Assess risks based on scores.
        
        Args:
            human_touch_score (float): Human touch score
            plagiarism_score (float): Plagiarism score
            
        Returns:
            dict: Risk assessment
        """
        risks = []
        risk_level = "Low"
        
        # AI-generated content risk
        if human_touch_score < 20:
            risks.append("Very high likelihood of AI-generated content")
            risk_level = "Critical"
        elif human_touch_score < 40:
            risks.append("High likelihood of AI assistance or generation")
            if risk_level != "Critical":
                risk_level = "High"
        elif human_touch_score < 60:
            risks.append("Moderate AI influence detected")
            if risk_level not in ["Critical", "High"]:
                risk_level = "Medium"
        
        # Plagiarism risk
        if plagiarism_score > 80:
            risks.append("Severe plagiarism detected - immediate review required")
            risk_level = "Critical"
        elif plagiarism_score > 60:
            risks.append("High plagiarism similarity - verification needed")
            if risk_level != "Critical":
                risk_level = "High"
        elif plagiarism_score > 40:
            risks.append("Moderate plagiarism concerns identified")
            if risk_level not in ["Critical", "High"]:
                risk_level = "Medium"
        
        # Combined risk assessment
        if human_touch_score < 30 and plagiarism_score > 50:
            risks.append("Combined AI generation and plagiarism concerns")
            risk_level = "Critical"
        
        if not risks:
            risks.append("Content appears to meet originality and authenticity standards")
        
        return {
            'level': risk_level,
            'issues': risks,
            'recommendation': self._get_risk_recommendation(risk_level)
        }
    
    def _get_risk_recommendation(self, risk_level):
        """
        Get recommendation based on risk level.
        
        Args:
            risk_level (str): Risk level
            
        Returns:
            str: Risk-based recommendation
        """
        recommendations = {
            "Critical": "Immediate manual review required before publication or submission",
            "High": "Thorough review recommended with additional verification",
            "Medium": "Standard review process with attention to flagged areas",
            "Low": "Content cleared for standard editorial review"
        }
        return recommendations.get(risk_level, "Review recommended")
    
    def _get_detailed_metrics(self, ai_results, plagiarism_results):
        """
        Extract detailed metrics from analysis results.
        
        Args:
            ai_results (dict): AI detection results
            plagiarism_results (dict): Plagiarism detection results
            
        Returns:
            dict: Detailed metrics summary
        """
        metrics = {
            'ai_detection': {
                'probability': ai_results.get('ai_probability', 0),
                'confidence': ai_results.get('confidence', 'Unknown')
            },
            'plagiarism_detection': {
                'similarity': plagiarism_results.get('similarity_score', 0),
                'confidence': plagiarism_results.get('confidence', 'Unknown')
            }
        }
        
        # Add advanced AI metrics if available
        if 'advanced_metrics' in ai_results:
            advanced = ai_results['advanced_metrics']
            metrics['ai_detection']['advanced'] = {
                'perplexity': advanced.get('perplexity_score'),
                'burstiness': advanced.get('burstiness_score'),
                'coherence': advanced.get('coherence_score'),
                'human_indicators': advanced.get('human_indicators')
            }
        
        # Add detailed plagiarism metrics if available
        if 'detailed_analysis' in plagiarism_results:
            analysis = plagiarism_results['detailed_analysis']
            metrics['plagiarism_detection']['detailed'] = {
                'lexical_diversity': analysis.get('lexical_diversity'),
                'common_phrases': analysis.get('common_phrases_found'),
                'originality_indicators': len(analysis.get('originality_indicators', []))
            }
        
        return metrics