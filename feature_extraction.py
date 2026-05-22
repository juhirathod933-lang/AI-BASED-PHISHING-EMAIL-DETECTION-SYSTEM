"""
Feature Extraction Module
Handles TF-IDF vectorization and feature engineering
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from preprocess import EmailPreprocessor

class FeatureExtractor:
    """Extracts features from preprocessed email text"""
    
    def __init__(self, max_features=5000):
        """
        Initialize TF-IDF Vectorizer
        
        Args:
            max_features (int): Maximum number of features for TF-IDF
        """
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=(1, 2),  # Use both unigrams and bigrams
            stop_words='english',
            lowercase=True
        )
        self.preprocessor = EmailPreprocessor()
        
    def fit_transform(self, texts):
        """
        Fit TF-IDF vectorizer and transform texts
        
        Args:
            texts (list): List of email texts
            
        Returns:
            numpy array: TF-IDF features
        """
        # Preprocess all texts
        processed_texts = [self.preprocessor.full_preprocess(text) for text in texts]
        
        # Fit and transform using TF-IDF
        tfidf_features = self.tfidf_vectorizer.fit_transform(processed_texts)
        
        return tfidf_features
    
    def transform(self, texts):
        """
        Transform texts using fitted vectorizer
        
        Args:
            texts (list): List of email texts
            
        Returns:
            numpy array: TF-IDF features
        """
        processed_texts = [self.preprocessor.full_preprocess(text) for text in texts]
        tfidf_features = self.tfidf_vectorizer.transform(processed_texts)
        
        return tfidf_features
    
    def extract_handcrafted_features(self, texts):
        """
        Extract handcrafted features from emails
        
        Args:
            texts (list): List of email texts
            
        Returns:
            pandas DataFrame: Handcrafted features
        """
        features_list = []
        
        for text in texts:
            features = self.preprocessor.extract_all_features(text)
            features_list.append(features)
        
        return pd.DataFrame(features_list)
    
    def get_feature_names(self):
        """Get names of TF-IDF features"""
        return self.tfidf_vectorizer.get_feature_names_out()