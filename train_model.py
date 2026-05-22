"""
A1-Based Phishing Email Detection System
Model Training Module
Trains and compares multiple A1 ML models for phishing detection
"""

import pandas as pd
import numpy as np
import pickle
import joblib
import os
import sys
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix
)
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from feature_extraction import FeatureExtractor
from preprocess import EmailPreprocessor

class PhishingModelTrainer:
    """Train and evaluate AI phishing detection models"""
    
    def __init__(self):
        self.models = {
            'AI Naive Bayes': MultinomialNB(),
            'AI Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
            'AI Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
        }
        self.best_model = None
        self.best_model_name = None
        self.best_accuracy = 0
        self.feature_extractor = None
        self.preprocessor = EmailPreprocessor()

    def run_training_pipeline(self, dataset_path):
        """
        Execute complete A1 training pipeline
        
        Args:
            dataset_path (str): Path to dataset CSV file
        """
        print("="*60)
        print("AI-Based Phishing Email Detection System")
        print("Starting A1 Training Pipeline")
        print("="*60)
        
    def load_dataset(self, filepath):
        """
        Load and validate dataset
        
        Args:
            filepath (str): Path to CSV file
            
        Returns:
            tuple: (texts, labels)
        """
        try:
            df = pd.read_csv(filepath)
            print(f"Dataset loaded: {df.shape[0]} samples, {df.shape[1]} features")
            
            # Check required columns
            if 'text' not in df.columns or 'label' not in df.columns:
                raise ValueError("Dataset must contain 'text' and 'label' columns")
            
            # Handle missing values
            df = df.dropna(subset=['text', 'label'])
            print(f"After dropping nulls: {df.shape[0]} samples")
            
            # Remove duplicates
            df = df.drop_duplicates(subset=['text'])
            print(f"After removing duplicates: {df.shape[0]} samples")
            
            # Convert labels to binary (0: safe, 1: phishing)
            df['label'] = df['label'].map(lambda x: 1 if str(x).lower() in ['phishing', '1', 'spam'] else 0)
            
            # Check class distribution
            phishing_count = df[df['label'] == 1].shape[0]
            safe_count = df[df['label'] == 0].shape[0]
            print(f"Class Distribution - Phishing: {phishing_count}, Safe: {safe_count}")
            
            return df['text'].values, df['label'].values
            
        except Exception as e:
            print(f"Error loading dataset: {e}")
            raise
    
    def prepare_features(self, texts):
        """
        Prepare features using TF-IDF and handcrafted features
        
        Args:
            texts (list): List of email texts
            
        Returns:
            tuple: (combined_features, tfidf_features, handcrafted_features)
        """
        # Initialize feature extractor
        self.feature_extractor = FeatureExtractor(max_features=5000)
        
        # Extract TF-IDF features
        print("Extracting TF-IDF features...")
        tfidf_features = self.feature_extractor.fit_transform(texts)
        
        # Extract handcrafted features
        print("Extracting handcrafted features...")
        handcrafted_features = self.feature_extractor.extract_handcrafted_features(texts)
        
        # Combine features
        combined_features = np.hstack([
            tfidf_features.toarray(),
            handcrafted_features.values
        ])
        
        print(f"Combined feature shape: {combined_features.shape}")
        
        return combined_features, tfidf_features, handcrafted_features
    
    def train_and_evaluate(self, X, y):
        """
        Train and evaluate all models
        
        Args:
            X (numpy array): Features
            y (numpy array): Labels
        """
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        print(f"\nTraining set size: {X_train.shape[0]}")
        print(f"Test set size: {X_test.shape[0]}")
        
        results = {}
        
        # Train each model
        for model_name, model in self.models.items():
            print(f"\n{'='*50}")
            print(f"Training {model_name}...")
            
            # Train model
            model.fit(X_train, y_train)
            
            # Make predictions
            y_pred = model.predict(X_test)
            
            # Calculate metrics
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred)
            recall = recall_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)
            
            # Cross-validation
            cv_scores = cross_val_score(model, X_train, y_train, cv=5)
            
            # Store results
            results[model_name] = {
                'model': model,
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'cv_mean': cv_scores.mean(),
                'cv_std': cv_scores.std(),
                'y_pred': y_pred,
                'y_test': y_test
            }
            
            print(f"Accuracy: {accuracy:.4f}")
            print(f"Precision: {precision:.4f}")
            print(f"Recall: {recall:.4f}")
            print(f"F1-Score: {f1:.4f}")
            print(f"CV Score (mean ± std): {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
            
            # Update best model
            if accuracy > self.best_accuracy:
                self.best_accuracy = accuracy
                self.best_model = model
                self.best_model_name = model_name
        
        return results, X_test, y_test
    
    def create_visualizations(self, results, X_test, y_test):
        """
        Create and save visualization plots
        
        Args:
            results (dict): Model results
            X_test (numpy array): Test features
            y_test (numpy array): Test labels
        """
        # 1. Model Comparison Bar Chart
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        models = list(results.keys())
        metrics = ['accuracy', 'precision', 'recall', 'f1_score']
        
        for idx, metric in enumerate(metrics):
            ax = axes[idx // 2, idx % 2]
            values = [results[model][metric] for model in models]
            bars = ax.bar(models, values, color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
            ax.set_title(f'Model Comparison - {metric.title()}', fontsize=14, fontweight='bold')
            ax.set_ylabel(metric.title())
            ax.set_ylim([0, 1])
            
            # Add value labels on bars
            for bar, value in zip(bars, values):
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                       f'{value:.3f}', ha='center', va='bottom', fontweight='bold')
        
        plt.suptitle('Phishing Detection Model Performance Comparison', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('model_comparison.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # 2. Confusion Matrices
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        for idx, (model_name, result) in enumerate(results.items()):
            cm = confusion_matrix(result['y_test'], result['y_pred'])
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[idx],
                       xticklabels=['Safe', 'Phishing'],
                       yticklabels=['Safe', 'Phishing'])
            axes[idx].set_title(f'{model_name}\nConfusion Matrix', fontsize=12, fontweight='bold')
            axes[idx].set_xlabel('Predicted')
            axes[idx].set_ylabel('Actual')
        
        plt.suptitle('Confusion Matrices for All Models', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig('confusion_matrices.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # 3. Accuracy Trends (if needed for cross-validation)
        fig, ax = plt.subplots(figsize=(10, 6))
        
        for model_name, result in results.items():
            cv_scores = result.get('cv_scores', [])
            if cv_scores:
                ax.plot(range(1, len(cv_scores)+1), cv_scores, marker='o', label=model_name)
        
        ax.set_title('Cross-Validation Performance Across Folds', fontsize=14, fontweight='bold')
        ax.set_xlabel('Fold')
        ax.set_ylabel('Accuracy')
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('cv_performance.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def generate_report(self, results, best_accuracy):
        """
        Generate comprehensive model report
        
        Args:
            results (dict): Model results
            best_accuracy (float): Best accuracy achieved
        """
        report = f"""
        {'='*60}
        PHISHING EMAIL DETECTION MODEL REPORT
        {'='*60}
        
        Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        
        {'='*60}
        MODEL PERFORMANCE SUMMARY
        {'='*60}
        
        """
        
        for model_name, result in results.items():
            report += f"""
        {model_name}:
        -------------
        Accuracy:  {result['accuracy']:.4f}
        Precision: {result['precision']:.4f}
        Recall:    {result['recall']:.4f}
        F1-Score:  {result['f1_score']:.4f}
        CV Mean:   {result['cv_mean']:.4f} ± {result['cv_std']:.4f}
        
        Classification Report:
        {classification_report(result['y_test'], result['y_pred'], target_names=['Safe', 'Phishing'])}
        
        {'-'*60}
        """
        
        report += f"""
        {'='*60}
        BEST MODEL
        {'='*60}
        
        Best Model: {self.best_model_name}
        Best Accuracy: {best_accuracy:.4f}
        
        {'='*60}
        RECOMMENDATIONS
        {'='*60}
        
        1. The {self.best_model_name} model shows the highest accuracy for phishing detection.
        2. Consider implementing this model in production.
        3. Regular retraining recommended with new phishing patterns.
        4. Monitor precision-recall tradeoff for business requirements.
        
        {'='*60}
        """
        
        # Save report
        with open('reports/model_report.txt', 'w') as f:
            f.write(report)
        
        print("\nReport saved to 'reports/model_report.txt'")
        
        return report
    
    def save_model(self, model_path='model.pkl', vectorizer_path='vectorizer.pkl'):
        """
        Save the best model and vectorizer
        
        Args:
            model_path (str): Path to save model
            vectorizer_path (str): Path to save vectorizer
        """
        if self.best_model:
            # Save model
            joblib.dump(self.best_model, model_path)
            print(f"Best model ({self.best_model_name}) saved to {model_path}")
            
            # Save vectorizer
            if self.feature_extractor:
                joblib.dump(self.feature_extractor, vectorizer_path)
                print(f"Feature extractor saved to {vectorizer_path}")
        else:
            print("No trained model found!")
    
    def run_training_pipeline(self, dataset_path):
        """
        Execute complete training pipeline
        
        Args:
            dataset_path (str): Path to dataset CSV file
        """
        print("Starting Phishing Email Detection Training Pipeline")
        print("="*60)
        
        # Load dataset
        texts, labels = self.load_dataset(dataset_path)
        
        # Prepare features
        X, tfidf_features, handcrafted = self.prepare_features(texts)
        
        # Train and evaluate models
        results, X_test, y_test = self.train_and_evaluate(X, labels)
        
        # Create visualizations
        print("\nGenerating visualizations...")
        self.create_visualizations(results, X_test, y_test)
        
        # Generate report
        print("\nGenerating report...")
        self.generate_report(results, self.best_accuracy)
        
        # Save model
        print("\nSaving model...")
        self.save_model()
        
        print("\n" + "="*60)
        print(f"Training Complete! Best Model: {self.best_model_name} with Accuracy: {self.best_accuracy:.4f}")
        print("="*60)
        
        return self.best_model, self.feature_extractor

# Run training if script executed directly
if __name__ == "__main__":
    trainer = PhishingModelTrainer()
    
    # Create dataset directory if not exists
    import os
    os.makedirs('dataset', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    
    # Check if dataset exists
    dataset_path = 'dataset/phishing_emails.csv'
    
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}")
        print("Please ensure dataset is placed in the correct location.")
    else:
        trainer.run_training_pipeline(dataset_path)