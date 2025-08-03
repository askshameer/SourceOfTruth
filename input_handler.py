import streamlit as st
import re
from urllib.parse import urlparse

class InputHandler:
    """Handles user input from text area or URL input with validation."""
    
    def __init__(self):
        """Initialize input handler with configuration."""
        self.MAX_TEXT_LENGTH = 50000  # Maximum characters
        self.MIN_TEXT_LENGTH = 10     # Minimum characters
        self.MAX_URL_LENGTH = 2048    # Maximum URL length
    
    def get_input(self):
        """
        Get input from user through Streamlit UI with persistent state.
        
        Returns:
            tuple: (input_type, input_data) where input_type is either "text" or "url"
                   and input_data is the actual text or URL string
        """
        # Initialize session state for input persistence
        if 'text_input' not in st.session_state:
            st.session_state.text_input = ""
        if 'url_input' not in st.session_state:
            st.session_state.url_input = ""
        
        # Add reset button at the top
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🔄 Reset All", help="Clear all inputs and start over"):
                st.session_state.text_input = ""
                st.session_state.url_input = ""
                st.rerun()
        
        # Create tabs for text input and URL input
        tab1, tab2 = st.tabs(["📝 Text Input", "🌐 URL Input"])
        
        with tab1:
            st.markdown("### Paste or type your text below:")
            text_input = st.text_area(
                "Text to analyze:", 
                value=st.session_state.text_input,
                height=300,
                placeholder="Paste the text you want to analyze here...",
                key="text_area_input"
            )
            
            # Update session state
            st.session_state.text_input = text_input
            
            # Add a character counter
            if text_input:
                st.caption(f"Character count: {len(text_input)}")
            
            if st.button("Analyze Text", key="analyze_text"):
                validation_result = self._validate_text_input(text_input)
                if validation_result != "valid":
                    st.warning(validation_result)
                    return None, None
                return "text", text_input.strip()
        
        with tab2:
            st.markdown("### Enter the URL of the webpage to analyze:")
            url_input = st.text_input(
                "URL to analyze:",
                value=st.session_state.url_input,
                placeholder="https://example.com/article",
                key="url_text_input"
            )
            
            # Update session state
            st.session_state.url_input = url_input
            
            if st.button("Analyze URL", key="analyze_url"):
                validation_result = self._validate_url_input(url_input)
                if validation_result != "valid":
                    st.warning(validation_result)
                    return None, None
                    
                return "url", url_input.strip()
                
        return None, None
    
    def _validate_text_input(self, text):
        """
        Validate text input for analysis.
        
        Args:
            text (str): Text to validate
            
        Returns:
            str: "valid" if valid, error message otherwise
        """
        if not text or not text.strip():
            return "Please enter some text to analyze."
        
        text = text.strip()
        
        if len(text) < self.MIN_TEXT_LENGTH:
            return f"Text is too short. Minimum {self.MIN_TEXT_LENGTH} characters required."
        
        if len(text) > self.MAX_TEXT_LENGTH:
            return f"Text is too long. Maximum {self.MAX_TEXT_LENGTH} characters allowed."
        
        # Check for potentially malicious content
        if self._contains_suspicious_content(text):
            return "Text contains potentially harmful content and cannot be analyzed."
        
        return "valid"
    
    def _validate_url_input(self, url):
        """
        Validate URL input for analysis.
        
        Args:
            url (str): URL to validate
            
        Returns:
            str: "valid" if valid, error message otherwise
        """
        if not url or not url.strip():
            return "Please enter a URL to analyze."
        
        url = url.strip()
        
        if len(url) > self.MAX_URL_LENGTH:
            return f"URL is too long. Maximum {self.MAX_URL_LENGTH} characters allowed."
        
        if not self._is_valid_url(url):
            return "Please enter a valid URL (must start with http:// or https://)."
        
        if not self._is_safe_url(url):
            return "URL appears to be unsafe and cannot be analyzed."
        
        return "valid"
    
    def _is_valid_url(self, url):
        """
        Perform comprehensive validation of URL format.
        
        Args:
            url (str): URL to validate
            
        Returns:
            bool: True if URL appears valid, False otherwise
        """
        try:
            result = urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except Exception:
            return False
    
    def _is_safe_url(self, url):
        """
        Check if URL is safe to fetch.
        
        Args:
            url (str): URL to check
            
        Returns:
            bool: True if URL appears safe, False otherwise
        """
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            
            # Block potentially dangerous domains
            blocked_domains = [
                'localhost', '127.0.0.1', '0.0.0.0',
                '10.', '172.', '192.168.',  # Private IP ranges
                'file://', 'ftp://', 'data:'
            ]
            
            for blocked in blocked_domains:
                if blocked in domain or url.lower().startswith(blocked):
                    return False
            
            return True
        except Exception:
            return False
    
    def _contains_suspicious_content(self, text):
        """
        Check for potentially suspicious or harmful content.
        
        Args:
            text (str): Text to check
            
        Returns:
            bool: True if suspicious content found, False otherwise
        """
        suspicious_patterns = [
            r'<script[^>]*>',  # Script tags
            r'javascript:',     # JavaScript URLs
            r'data:text/html',  # Data URLs
            r'\\x[0-9a-fA-F]{2}',  # Hex encoded content
            r'%[0-9a-fA-F]{2}',     # URL encoded content (excessive)
        ]
        
        text_lower = text.lower()
        
        for pattern in suspicious_patterns:
            if re.search(pattern, text_lower):
                return True
        
        return False