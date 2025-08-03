import streamlit as st

class ResultsDisplay:
    """Enhanced results display with comprehensive metrics and visualizations."""
    
    def show_results(self, scores, ai_results, plagiarism_results):
        """
        Display all enhanced analysis results.
        
        Args:
            scores (dict): Calculated scores with enhanced metrics
            ai_results (dict): AI detection results with advanced features
            plagiarism_results (dict): Plagiarism detection results with detailed analysis
        """
        # Display overall scores with confidence and risk assessment
        self._display_overall_scores(scores)
        
        # Display confidence and risk assessment
        if 'overall_confidence' in scores:
            self._display_confidence_assessment(scores['overall_confidence'])
        
        if 'risk_assessment' in scores:
            self._display_risk_assessment(scores['risk_assessment'])
        
        # Display enhanced detailed results
        self._display_detailed_results(ai_results, plagiarism_results)
        
        # Display advanced metrics if available
        if 'detailed_metrics' in scores:
            self._display_advanced_metrics(scores['detailed_metrics'])
        
        # Display recommendations
        self._display_recommendations(scores['recommendations'])
    
    def _display_overall_scores(self, scores):
        """Display the overall human touch and plagiarism scores."""
        st.header("Analysis Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Human Touch Score")
            st.progress(scores['human_touch_score'] / 100)
            st.markdown(f"**{scores['human_touch_score']:.1f}/100**")
            st.caption(scores['interpretations']['human_touch_interpretation'])
            
            # Add color coding
            if scores['human_touch_score'] >= 80:
                st.success("High human touch - Content appears very original")
            elif scores['human_touch_score'] >= 60:
                st.info("Moderate human touch - Content has original elements")
            elif scores['human_touch_score'] >= 40:
                st.warning("Balanced human/AI influence")
            else:
                st.error("Low human touch - Content appears AI-generated")
        
        with col2:
            st.subheader("Plagiarism Score")
            st.progress(scores['plagiarism_score'] / 100)
            st.markdown(f"**{scores['plagiarism_score']:.1f}/100**")
            st.caption(scores['interpretations']['plagiarism_interpretation'])
            
            # Add color coding
            if scores['plagiarism_score'] <= 20:
                st.success("Low plagiarism - Content appears original")
            elif scores['plagiarism_score'] <= 40:
                st.info("Moderate plagiarism - Mostly original content")
            elif scores['plagiarism_score'] <= 60:
                st.warning("Moderate plagiarism - Some unoriginal elements")
            else:
                st.error("High plagiarism - Significant copied content")
    
    def _display_detailed_results(self, ai_results, plagiarism_results):
        """Display detailed analysis results."""
        st.header("Detailed Analysis")
        
        with st.expander("🔍 AI Detection Details"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**AI Probability:**")
                st.progress(ai_results['ai_probability'])
                st.markdown(f"{ai_results['ai_probability']:.2%}")
                
                st.markdown("**Human Probability:**")
                st.progress(ai_results['human_probability'])
                st.markdown(f"{ai_results['human_probability']:.2%}")
            
            with col2:
                st.markdown("**Confidence Level:**")
                st.markdown(f"**{ai_results['confidence']}**")
                
                # Display detailed analysis
                details = ai_results['details']
                st.markdown("**Text Statistics:**")
                st.markdown(f"- Words: {details['word_count']}")
                st.markdown(f"- Sentences: {details['sentence_count']}")
                st.markdown(f"- Avg. Sentence Length: {details['avg_sentence_length']:.1f} words")
                st.markdown(f"- Vocabulary Richness: {details['type_token_ratio']:.3f}")
                
                # Display advanced AI metrics if available
                if 'advanced_metrics' in ai_results:
                    st.markdown("**Advanced Metrics:**")
                    advanced = ai_results['advanced_metrics']
                    if advanced.get('perplexity_score') is not None:
                        st.markdown(f"- Perplexity: {advanced['perplexity_score']:.3f}")
                    if advanced.get('burstiness_score') is not None:
                        st.markdown(f"- Burstiness: {advanced['burstiness_score']:.3f}")
                    if advanced.get('human_indicators') is not None:
                        st.markdown(f"- Human Indicators: {advanced['human_indicators']:.3f}")
        
        with st.expander("📚 Plagiarism Detection Details"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Similarity Score:**")
                st.progress(plagiarism_results['similarity_score'] / 100)
                st.markdown(f"{plagiarism_results['similarity_score']:.1f}/100")
                
                st.markdown("**Exact Match Score:**")
                st.progress(plagiarism_results['exact_match_score'] / 100)
                st.markdown(f"{plagiarism_results['exact_match_score']:.1f}/100")
            
            with col2:
                st.markdown("**N-gram Similarity:**")
                st.progress(plagiarism_results['ngram_score'] / 100)
                st.markdown(f"{plagiarism_results['ngram_score']:.1f}/100")
                
                st.markdown("**Semantic Similarity:**")
                st.progress(plagiarism_results['semantic_score'] / 100)
                st.markdown(f"{plagiarism_results['semantic_score']:.1f}/100")
                
                # Display additional metrics if available
                if 'fuzzy_match_score' in plagiarism_results:
                    st.markdown("**Fuzzy Match Score:**")
                    st.progress(plagiarism_results['fuzzy_match_score'] / 100)
                    st.markdown(f"{plagiarism_results['fuzzy_match_score']:.1f}/100")
                
                st.markdown("**Confidence Level:**")
                st.markdown(f"**{plagiarism_results['confidence']}**")
            
            # Display suspicious segments if any
            if plagiarism_results['suspicious_segments']:
                st.markdown("**Suspicious Segments Found:**")
                for i, segment in enumerate(plagiarism_results['suspicious_segments'][:5]):  # Limit to 5
                    st.markdown(f"{i+1}. {segment}")
            else:
                st.markdown("**No suspicious segments found.**")
            
            # Display detailed analysis if available
            if 'detailed_analysis' in plagiarism_results:
                analysis = plagiarism_results['detailed_analysis']
                st.markdown("**Text Analysis:**")
                st.markdown(f"- Lexical Diversity: {analysis.get('lexical_diversity', 'N/A')}")
                st.markdown(f"- Common Phrases Found: {analysis.get('common_phrases_found', 0)}")
                
                originality_indicators = analysis.get('originality_indicators', [])
                if originality_indicators:
                    st.markdown("**Originality Indicators:**")
                    for indicator in originality_indicators[:3]:  # Show top 3
                        st.markdown(f"- {indicator}")
    
    def _display_recommendations(self, recommendations):
        """Display recommendations for improving content."""
        st.header("Recommendations")
        
        if recommendations:
            st.markdown("Based on the analysis, here are some recommendations to improve your content:")
            for i, recommendation in enumerate(recommendations, 1):
                st.markdown(f"{i}. {recommendation}")
        else:
            st.success("Your content looks great! No recommendations at this time.")
    
    def _display_confidence_assessment(self, confidence):
        """
        Display overall confidence assessment.
        
        Args:
            confidence (dict): Confidence assessment data
        """
        st.header("Analysis Confidence")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Display confidence level with appropriate styling
            confidence_level = confidence['level']
            confidence_score = confidence['score']
            
            if confidence_level == "High":
                st.success(f"🎯 {confidence_level} Confidence ({confidence_score:.1%})")
            elif confidence_level == "Medium":
                st.info(f"⚖️ {confidence_level} Confidence ({confidence_score:.1%})")
            else:
                st.warning(f"⚠️ {confidence_level} Confidence ({confidence_score:.1%})")
            
            st.markdown(confidence['explanation'])
        
        with col2:
            st.markdown("**Confidence Factors:**")
            factors = confidence['factors']
            for factor_name, factor_value in factors.items():
                factor_display = factor_name.replace('_', ' ').title()
                st.progress(factor_value)
                st.caption(f"{factor_display}: {factor_value:.1%}")
    
    def _display_risk_assessment(self, risk_assessment):
        """
        Display risk assessment.
        
        Args:
            risk_assessment (dict): Risk assessment data
        """
        st.header("Risk Assessment")
        
        risk_level = risk_assessment['level']
        
        # Display risk level with appropriate styling
        if risk_level == "Critical":
            st.error(f"🚨 {risk_level} Risk Level")
        elif risk_level == "High":
            st.warning(f"⚠️ {risk_level} Risk Level")
        elif risk_level == "Medium":
            st.info(f"ℹ️ {risk_level} Risk Level")
        else:
            st.success(f"✅ {risk_level} Risk Level")
        
        # Display risk issues
        st.markdown("**Risk Factors:**")
        for issue in risk_assessment['issues']:
            st.markdown(f"• {issue}")
        
        # Display recommendation
        st.markdown(f"**Recommendation:** {risk_assessment['recommendation']}")
    
    def _display_advanced_metrics(self, detailed_metrics):
        """
        Display advanced analysis metrics.
        
        Args:
            detailed_metrics (dict): Detailed metrics from analysis
        """
        with st.expander("📊 Advanced Metrics"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**AI Detection Metrics:**")
                ai_metrics = detailed_metrics['ai_detection']
                st.markdown(f"- AI Probability: {ai_metrics['probability']:.1%}")
                st.markdown(f"- Confidence: {ai_metrics['confidence']}")
                
                if 'advanced' in ai_metrics:
                    advanced = ai_metrics['advanced']
                    st.markdown("**Advanced AI Features:**")
                    for metric, value in advanced.items():
                        if value is not None:
                            metric_name = metric.replace('_', ' ').title()
                            if isinstance(value, float):
                                st.markdown(f"- {metric_name}: {value:.3f}")
                            else:
                                st.markdown(f"- {metric_name}: {value}")
            
            with col2:
                st.markdown("**Plagiarism Detection Metrics:**")
                plag_metrics = detailed_metrics['plagiarism_detection']
                st.markdown(f"- Similarity: {plag_metrics['similarity']:.1f}%")
                st.markdown(f"- Confidence: {plag_metrics['confidence']}")
                
                if 'detailed' in plag_metrics:
                    detailed = plag_metrics['detailed']
                    st.markdown("**Detailed Plagiarism Features:**")
                    for metric, value in detailed.items():
                        if value is not None:
                            metric_name = metric.replace('_', ' ').title()
                            if isinstance(value, float):
                                st.markdown(f"- {metric_name}: {value:.3f}")
                            else:
                                st.markdown(f"- {metric_name}: {value}")