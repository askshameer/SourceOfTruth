import streamlit as st
import requests
from bs4 import BeautifulSoup
import time
import hashlib
import os
import json
from datetime import datetime, timedelta
from collections import defaultdict

class ContentFetcher:
    """Fetches content from URLs or processes direct text input with caching and rate limiting."""
    
    def __init__(self):
        """Initialize content fetcher with caching and rate limiting."""
        self.cache_dir = ".cache"
        self.cache_expiry_hours = 24  # Cache expires after 24 hours
        self.rate_limit_requests = 10  # Max requests per minute
        self.rate_limit_window = 60   # Window in seconds
        self.request_times = defaultdict(list)
        
        # Create cache directory if it doesn't exist
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)
        
        # Request timeout settings
        self.timeout = 15
        self.max_content_length = 1000000  # 1MB limit
    
    def fetch_content(self, input_type, input_data):
        """
        Fetch content based on input type with caching and rate limiting.
        
        Args:
            input_type (str): Either "text" or "url"
            input_data (str): The actual text or URL
            
        Returns:
            str: The fetched or processed content, or None if failed
        """
        if input_type == "text":
            return self._process_text_input(input_data)
        elif input_type == "url":
            # Check rate limiting first
            if not self._check_rate_limit():
                st.error("Rate limit exceeded. Please wait a moment before making another request.")
                return None
            
            # Try to get from cache first
            cached_content = self._get_cached_content(input_data)
            if cached_content:
                st.info("📁 Content loaded from cache")
                return cached_content
            
            # Fetch fresh content
            content = self._scrape_url(input_data)
            if content:
                self._cache_content(input_data, content)
            
            return content
        return None
    
    def _scrape_url(self, url):
        """
        Scrape content from a URL.
        
        Args:
            url (str): URL to scrape
            
        Returns:
            str: Extracted text content, or None if failed
        """
        try:
            # Add a user agent to avoid being blocked by some websites
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            # Make the request with enhanced timeout and size checks
            response = requests.get(url, headers=headers, timeout=self.timeout, stream=True)
            response.raise_for_status()
            
            # Check content length
            content_length = response.headers.get('content-length')
            if content_length and int(content_length) > self.max_content_length:
                st.error(f"Content too large ({content_length} bytes). Maximum allowed: {self.max_content_length} bytes.")
                return None
            
            # Read content with size limit
            content = b''
            for chunk in response.iter_content(chunk_size=8192):
                content += chunk
                if len(content) > self.max_content_length:
                    st.error("Content size exceeded during download.")
                    return None
            
            # Parse the HTML content
            soup = BeautifulSoup(content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header", "aside"]):
                script.decompose()
            
            # Try to find the main content area
            # Look for common content containers
            content_selectors = [
                "article",
                "[role='main']",
                "main",
                ".content",
                ".post",
                ".article",
                "div[class*='content']",
                "div[class*='post']",
                "div[class*='article']"
            ]
            
            text = ""
            content_found = False
            
            # Try to find main content using selectors
            for selector in content_selectors:
                elements = soup.select(selector)
                if elements:
                    text = " ".join([elem.get_text() for elem in elements])
                    content_found = True
                    break
            
            # If no main content found, get text from body
            if not content_found:
                body = soup.find('body')
                if body:
                    text = body.get_text()
                else:
                    text = soup.get_text()
            
            # Clean up the text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return text
            
        except requests.exceptions.Timeout:
            st.error(f"Timeout error: The website took too long to respond (>{self.timeout}s).")
            return None
        except requests.exceptions.RequestException as e:
            st.error(f"Error fetching URL: {str(e)}")
            return None
        except requests.exceptions.ConnectionError:
            st.error("Connection error: Unable to connect to the website.")
            return None
        except Exception as e:
            st.error(f"Error processing content: {str(e)}")
            return None
    
    def _process_text_input(self, text):
        """
        Process direct text input with basic validation.
        
        Args:
            text (str): Input text to process
            
        Returns:
            str: Processed text
        """
        # Basic text processing and validation
        if not text or not text.strip():
            return None
        
        # Remove potentially dangerous content
        text = self._sanitize_text(text)
        
        return text.strip()
    
    def _sanitize_text(self, text):
        """
        Sanitize text input to remove potentially harmful content.
        
        Args:
            text (str): Text to sanitize
            
        Returns:
            str: Sanitized text
        """
        # Remove HTML tags
        soup = BeautifulSoup(text, 'html.parser')
        text = soup.get_text()
        
        # Remove excessive whitespace
        lines = (line.strip() for line in text.splitlines())
        text = '\n'.join(line for line in lines if line)
        
        return text
    
    def _check_rate_limit(self):
        """
        Check if the current request is within rate limits.
        
        Returns:
            bool: True if request is allowed, False if rate limited
        """
        current_time = time.time()
        client_ip = self._get_client_identifier()
        
        # Clean old requests outside the window
        cutoff_time = current_time - self.rate_limit_window
        self.request_times[client_ip] = [
            req_time for req_time in self.request_times[client_ip] 
            if req_time > cutoff_time
        ]
        
        # Check if within limit
        if len(self.request_times[client_ip]) >= self.rate_limit_requests:
            return False
        
        # Add current request
        self.request_times[client_ip].append(current_time)
        return True
    
    def _get_client_identifier(self):
        """
        Get a client identifier for rate limiting.
        
        Returns:
            str: Client identifier
        """
        # For Streamlit, we'll use a session-based identifier
        # In a real deployment, you might use IP address or user ID
        if 'client_id' not in st.session_state:
            st.session_state.client_id = hashlib.md5(str(time.time()).encode()).hexdigest()[:8]
        return st.session_state.client_id
    
    def _get_cache_key(self, url):
        """
        Generate a cache key for a URL.
        
        Args:
            url (str): URL to generate key for
            
        Returns:
            str: Cache key
        """
        return hashlib.md5(url.encode()).hexdigest()
    
    def _get_cached_content(self, url):
        """
        Get cached content for a URL if it exists and is not expired.
        
        Args:
            url (str): URL to check cache for
            
        Returns:
            str or None: Cached content if available, None otherwise
        """
        cache_key = self._get_cache_key(url)
        cache_file = os.path.join(self.cache_dir, f"{cache_key}.json")
        
        if not os.path.exists(cache_file):
            return None
        
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                cache_data = json.load(f)
            
            # Check if cache is expired
            cached_time = datetime.fromisoformat(cache_data['timestamp'])
            expiry_time = cached_time + timedelta(hours=self.cache_expiry_hours)
            
            if datetime.now() > expiry_time:
                # Cache expired, remove file
                os.remove(cache_file)
                return None
            
            return cache_data['content']
        
        except (json.JSONDecodeError, KeyError, ValueError):
            # Invalid cache file, remove it
            try:
                os.remove(cache_file)
            except OSError:
                pass
            return None
    
    def _cache_content(self, url, content):
        """
        Cache content for a URL.
        
        Args:
            url (str): URL that was fetched
            content (str): Content to cache
        """
        cache_key = self._get_cache_key(url)
        cache_file = os.path.join(self.cache_dir, f"{cache_key}.json")
        
        cache_data = {
            'url': url,
            'content': content,
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False)
        except OSError:
            # Ignore cache write errors
            pass
    
    def clear_cache(self):
        """
        Clear all cached content.
        """
        try:
            for filename in os.listdir(self.cache_dir):
                if filename.endswith('.json'):
                    os.remove(os.path.join(self.cache_dir, filename))
            st.success("Cache cleared successfully")
        except OSError:
            st.error("Failed to clear cache")
    
    def get_cache_stats(self):
        """
        Get statistics about the cache.
        
        Returns:
            dict: Cache statistics
        """
        try:
            cache_files = [f for f in os.listdir(self.cache_dir) if f.endswith('.json')]
            total_size = sum(os.path.getsize(os.path.join(self.cache_dir, f)) for f in cache_files)
            
            return {
                'cache_entries': len(cache_files),
                'total_size_bytes': total_size,
                'total_size_mb': round(total_size / (1024 * 1024), 2)
            }
        except OSError:
            return {
                'cache_entries': 0,
                'total_size_bytes': 0,
                'total_size_mb': 0
            }