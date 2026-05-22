"""
Text Preprocessing Module for Phishing Email Detection
Handles cleaning and normalization of email text data
"""

import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class EmailPreprocessor:
    """Handles all text preprocessing operations for emails"""
    
    def __init__(self):
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words('english'))
        
    def lower_case(self, text):
        """Convert text to lowercase"""
        return text.lower() if isinstance(text, str) else ""
    
    def remove_punctuation(self, text):
        """Remove special characters and punctuation"""
        return re.sub(r'[^\w\s]', ' ', text)
    
    def remove_numbers(self, text):
        """Remove numeric characters"""
        return re.sub(r'\d+', '', text)
    
    def remove_extra_spaces(self, text):
        """Remove extra whitespace and newlines"""
        return re.sub(r'\s+', ' ', text).strip()
    
    def remove_stopwords(self, text):
        """Remove common stopwords from text"""
        tokens = word_tokenize(text)
        filtered_tokens = [word for word in tokens if word not in self.stop_words]
        return ' '.join(filtered_tokens)
    
    def apply_stemming(self, text):
        """Apply Porter stemming to words"""
        tokens = word_tokenize(text)
        stemmed_tokens = [self.stemmer.stem(token) for token in tokens]
        return ' '.join(stemmed_tokens)
    
    def extract_urls(self, text):
        """Extract URLs from email text"""
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        urls = re.findall(url_pattern, text)
        return len(urls), urls
    
    def extract_suspicious_keywords(self, text):
        """Extract phishing-related keywords"""
        phishing_keywords = [
            'verify', 'account', 'suspend', 'urgent', 'click', 'link', 
            'update', 'confirm', 'security', 'alert', 'bank', 'password',
            'social security', 'credit card', 'login', 'immediate', 'action required',
            'verify your account', 'unusual activity', 'locked', 'limited access'
        ]
        
        text_lower = text.lower()
        found_keywords = [kw for kw in phishing_keywords if kw in text_lower]
        return len(found_keywords), found_keywords
    
    def count_special_chars(self, text):
        """Count special characters in text"""
        special_chars = r'[!@#$%^&*()_+{}\[\]:;<>,.?/~\\|]'
        return len(re.findall(special_chars, text))
    
    def get_email_length(self, text):
        """Get length of email text"""
        return len(text)
    
    def full_preprocess(self, text):
        """
        Complete preprocessing pipeline for email text
        
        Args:
            text (str): Raw email text
            
        Returns:
            str: Preprocessed text ready for feature extraction
        """
        if not isinstance(text, str):
            text = str(text)
        
        # Apply preprocessing steps
        text = self.lower_case(text)
        text = self.remove_punctuation(text)
        text = self.remove_numbers(text)
        text = self.remove_extra_spaces(text)
        text = self.remove_stopwords(text)
        text = self.apply_stemming(text)
        
        return text
    
    def extract_all_features(self, text):
        """
        Extract additional features for phishing detection
        
        Returns:
            dict: Dictionary containing extracted features
        """
        url_count, urls = self.extract_urls(text)
        keyword_count, keywords = self.extract_suspicious_keywords(text)
        special_char_count = self.count_special_chars(text)
        email_length = self.get_email_length(text)
        
        return {
            'url_count': url_count,
            'suspicious_keyword_count': keyword_count,
            'special_char_count': special_char_count,
            'email_length': email_length,
            'has_url': 1 if url_count > 0 else 0,
            'has_suspicious_keywords': 1 if keyword_count > 0 else 0
        }

# Example usage
if __name__ == "__main__":
    preprocessor = EmailPreprocessor()
    
    # Test with sample email
    sample_email = "URGENT: Your account has been suspended! Click https://fake-bank.com/verify to reactivate."
    
    processed = preprocessor.full_preprocess(sample_email)
    features = preprocessor.extract_all_features(sample_email)
    
    print("Original:", sample_email)
    print("Processed:", processed)
    print("Features:", features)