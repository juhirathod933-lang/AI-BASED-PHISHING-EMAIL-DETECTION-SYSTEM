"""
Utility Functions for Phishing Detection System
"""

import re
import hashlib
from datetime import datetime
import streamlit as st

def calculate_hash(text):
    """Calculate MD5 hash of text for caching"""
    return hashlib.md5(text.encode()).hexdigest()

def validate_email_input(text):
    """
    Validate email input
    
    Args:
        text (str): Email text to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not text or text.strip() == "":
        return False, "Email content cannot be empty"
    
    if len(text.strip()) < 10:
        return False, "Email content is too short (minimum 10 characters)"
    
    if len(text.strip()) > 50000:
        return False, "Email content is too long (maximum 50000 characters)"
    
    return True, None

def extract_indicators(email_text):
    """
    Extract phishing indicators from email
    
    Args:
        email_text (str): Email text
        
    Returns:
        dict: Dictionary of indicators
    """
    indicators = {
        'urgent_words': [],
        'suspicious_links': [],
        'fake_domains': [],
        'threat_level': 'Low'
    }
    
    # Check for urgent words
    urgent_patterns = [
        r'\b(urgent|immediate|asap|quickly)\b',
        r'\b(verify|confirm|update|validate)\b',
        r'\b(suspended|locked|deactivated|restricted)\b'
    ]
    
    for pattern in urgent_patterns:
        matches = re.findall(pattern, email_text, re.IGNORECASE)
        indicators['urgent_words'].extend(matches)
    
    # Extract suspicious links
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    urls = re.findall(url_pattern, email_text)
    
    # Check for suspicious domains
    suspicious_domains = ['secure', 'verify', 'account', 'update', 'login']
    for url in urls:
        for domain in suspicious_domains:
            if domain in url.lower():
                indicators['suspicious_links'].append(url)
                break
    
    # Determine threat level
    threat_score = len(indicators['urgent_words']) + len(indicators['suspicious_links'])
    
    if threat_score >= 5:
        indicators['threat_level'] = 'Critical'
    elif threat_score >= 3:
        indicators['threat_level'] = 'High'
    elif threat_score >= 1:
        indicators['threat_level'] = 'Medium'
    else:
        indicators['threat_level'] = 'Low'
    
    return indicators

def generate_prediction_report(email_text, prediction, confidence, features):
    """
    Generate detailed prediction report
    
    Args:
        email_text (str): Original email text
        prediction (str): Prediction result
        confidence (float): Confidence score
        features (dict): Extracted features
        
    Returns:
        str: Formatted report
    """
    report = f"""
    PHISHING DETECTION REPORT
    {'='*50}
    Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    EMAIL CONTENT:
    {email_text[:500]}{'...' if len(email_text) > 500 else ''}
    
    ANALYSIS RESULT:
    {'='*30}
    Classification: {prediction}
    Confidence: {confidence:.2%}
    
    FEATURE ANALYSIS:
    {'='*30}
    - URL Count: {features.get('url_count', 0)}
    - Suspicious Keywords: {features.get('suspicious_keyword_count', 0)}
    - Special Characters: {features.get('special_char_count', 0)}
    - Email Length: {features.get('email_length', 0)} characters
    - Contains URL: {'Yes' if features.get('has_url', 0) else 'No'}
    - Suspicious Keywords Present: {'Yes' if features.get('has_suspicious_keywords', 0) else 'No'}
    
    RECOMMENDATION:
    {'='*30}
    """
    
    if prediction == "Phishing ⚠️":
        report += """
    - DO NOT click on any links in this email
    - DO NOT reply or provide any personal information
    - Mark this email as spam/phishing
    - Delete the email immediately
    - Report to your IT security team
        """
    else:
        report += """
    - This email appears to be legitimate
    - Exercise normal caution with links and attachments
    - Verify sender if suspicious
        """
    
    return report

def display_metrics_card(metrics):
    """
    Display metrics in a styled card
    
    Args:
        metrics (dict): Dictionary of metrics
    """
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Accuracy", f"{metrics.get('accuracy', 0):.2%}")
    with col2:
        st.metric("Precision", f"{metrics.get('precision', 0):.2%}")
    with col3:
        st.metric("Recall", f"{metrics.get('recall', 0):.2%}")
    with col4:
        st.metric("F1 Score", f"{metrics.get('f1_score', 0):.2%}")

# Cyber security themed CSS
def load_css():
    """Load custom CSS for dark mode and cyber security theme"""
    st.markdown("""
    <style>
        /* Dark mode background */
        .stApp {
            background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        }
        
        /* Main container styling */
        .main {
            background-color: #1a1a2e;
            color: #ffffff;
        }
        
        /* Card styling for dark mode */
        .prediction-card {
            border-radius: 15px;
            padding: 20px;
            margin: 10px 0;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(10px);
        }
        
        .phishing {
            background: linear-gradient(135deg, #ff0000 0%, #800000 100%);
            color: white;
            border-left: 5px solid #ff4444;
        }
        
        .safe {
            background: linear-gradient(135deg, #00c853 0%, #00695c 100%);
            color: white;
            border-left: 5px solid #00ff88;
        }
        
        /* Button styling for dark mode */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 10px 30px;
            border-radius: 25px;
            font-weight: bold;
            transition: transform 0.3s;
        }
        
        .stButton > button:hover {
            transform: scale(1.05);
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
            box-shadow: 0 0 20px rgba(102, 126, 234, 0.5);
        }
        
        /* Sidebar dark mode */
        .css-1d391kg, .css-1633s36 {
            background: linear-gradient(180deg, #0a0a1a 0%, #1a1a2e 100%);
        }
        
        /* Text input dark mode */
        .stTextArea textarea {
            background-color: #1e1e2e;
            color: #ffffff;
            border: 1px solid #667eea;
            border-radius: 10px;
        }
        
        .stTextArea textarea:focus {
            border-color: #764ba2;
            box-shadow: 0 0 10px rgba(118, 75, 162, 0.3);
        }
        
        /* Headers dark mode */
        h1, h2, h3, h4, h5, h6 {
            color: #ffffff !important;
            font-family: 'Courier New', monospace;
        }
        
        /* Metrics dark mode */
        .stMetric {
            background-color: #1e1e2e;
            border-radius: 10px;
            padding: 10px;
            border: 1px solid #667eea;
        }
        
        .stMetric label {
            color: #a0a0ff !important;
        }
        
        .stMetric value {
            color: #ffffff !important;
        }
        
        /* Info boxes dark mode */
        .stAlert, .stInfo, .stWarning, .stSuccess {
            background-color: #1e1e2e !important;
            color: #ffffff !important;
        }
        
        /* Expander dark mode */
        .streamlit-expanderHeader {
            background-color: #1e1e2e !important;
            color: #ffffff !important;
            border-radius: 10px;
        }
        
        /* Tabs dark mode */
        .stTabs [data-baseweb="tab-list"] {
            background-color: #1e1e2e;
            border-radius: 10px;
        }
        
        .stTabs [data-baseweb="tab"] {
            color: #ffffff !important;
        }
        
        /* Glowing effect for predictions */
        @keyframes glow {
            from { box-shadow: 0 0 5px #667eea; }
            to { box-shadow: 0 0 20px #667eea; }
        }
        
        .prediction-card {
            animation: glow 2s infinite alternate;
        }
        
        /* Sidebar text */
        .css-1v3fvcr, .css-1y4p8pa {
            color: #ffffff !important;
        }
        
        /* Footer */
        footer {
            color: #888888;
            text-align: center;
        }
    </style>
    """, unsafe_allow_html=True)

def validate_email_input(text):
    """Validate email input"""
    if not text or text.strip() == "":
        return False, "Email content cannot be empty"
    if len(text.strip()) < 10:
        return False, "Email content is too short (minimum 10 characters)"
    return True, None

def extract_indicators(email_text):
    """Extract phishing indicators"""
    indicators = {
        'urgent_words': [],
        'suspicious_links': [],
        'fake_domains': [],
        'threat_level': 'Low'
    }
    
    urgent_patterns = [
        r'\b(urgent|immediate|asap|quickly)\b',
        r'\b(verify|confirm|update|validate)\b',
        r'\b(suspended|locked|deactivated|restricted)\b'
    ]
    
    for pattern in urgent_patterns:
        matches = re.findall(pattern, email_text, re.IGNORECASE)
        indicators['urgent_words'].extend(matches)
    
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    urls = re.findall(url_pattern, email_text)
    
    suspicious_domains = ['secure', 'verify', 'account', 'update', 'login']
    for url in urls:
        for domain in suspicious_domains:
            if domain in url.lower():
                indicators['suspicious_links'].append(url)
                break
    
    threat_score = len(indicators['urgent_words']) + len(indicators['suspicious_links'])
    
    if threat_score >= 5:
        indicators['threat_level'] = 'Critical'
    elif threat_score >= 3:
        indicators['threat_level'] = 'High'
    elif threat_score >= 1:
        indicators['threat_level'] = 'Medium'
    else:
        indicators['threat_level'] = 'Low'
    
    return indicators

def generate_prediction_report(email_text, prediction, confidence, features):
    """Generate detailed prediction report"""
    report = f"""
    PHISHING DETECTION REPORT
    {'='*50}
    Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    EMAIL CONTENT:
    {email_text[:500]}{'...' if len(email_text) > 500 else ''}
    
    ANALYSIS RESULT:
    {'='*30}
    Classification: {prediction}
    Confidence: {confidence:.2%}
    
    FEATURE ANALYSIS:
    {'='*30}
    - URL Count: {features.get('url_count', 0)}
    - Suspicious Keywords: {features.get('suspicious_keyword_count', 0)}
    - Special Characters: {features.get('special_char_count', 0)}
    - Email Length: {features.get('email_length', 0)} characters
    """
    return report

def display_metrics_card(metrics):
    """Display metrics in styled cards"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Accuracy", f"{metrics.get('accuracy', 0):.2%}")
    with col2:
        st.metric("Precision", f"{metrics.get('precision', 0):.2%}")
    with col3:
        st.metric("Recall", f"{metrics.get('recall', 0):.2%}")
    with col4:
        st.metric("F1 Score", f"{metrics.get('f1_score', 0):.2%}")