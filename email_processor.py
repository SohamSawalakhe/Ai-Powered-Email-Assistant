# email_processor.py
import pandas as pd
import numpy as np
import re
from datetime import datetime, timedelta
from textblob import TextBlob
import nltk
from collections import Counter

class EmailProcessor:
    def __init__(self):
        self.urgent_keywords = [
            'urgent', 'critical', 'immediate', 'emergency', 'asap', 
            'cannot access', 'down', 'blocked', 'error', 'issue',
            'problem', 'help needed', 'stuck', 'broken'
        ]
        
        self.categories = {
            'login': ['login', 'log in', 'access', 'password', 'signin'],
            'billing': ['billing', 'payment', 'charge', 'refund', 'invoice'],
            'technical': ['api', 'integration', 'server', 'downtime', 'bug'],
            'account': ['account', 'verification', 'verify', 'register'],
            'general': ['query', 'question', 'help', 'support', 'information']
        }
    
    def filter_support_emails(self, df):
        """Filter emails with support-related keywords"""
        support_keywords = ['support', 'query', 'request', 'help']
        mask = df['subject'].str.lower().str.contains('|'.join(support_keywords), na=False)
        return df[mask].copy()
    
    def analyze_sentiment(self, text):
        """Analyze sentiment using TextBlob"""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        else:
            return 'neutral'
    
    def detect_priority(self, subject, body):
        """Detect priority based on urgent keywords"""
        text = f"{subject} {body}".lower()
        
        urgent_count = sum(1 for keyword in self.urgent_keywords 
                          if keyword in text)
        
        return 'urgent' if urgent_count > 0 else 'normal'
    
    def categorize_email(self, subject, body):
        """Categorize email based on content"""
        text = f"{subject} {body}".lower()
        
        scores = {}
        for category, keywords in self.categories.items():
            scores[category] = sum(1 for keyword in keywords if keyword in text)
        
        return max(scores, key=scores.get) if max(scores.values()) > 0 else 'general'
    
    def extract_contact_info(self, body):
        """Extract contact information from email body"""
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        
        phones = re.findall(phone_pattern, body)
        emails = re.findall(email_pattern, body)
        
        return {
            'phones': phones,
            'emails': emails
        }
    
    def process_emails(self, df):
        """Process all emails and add analysis columns"""
        processed_df = self.filter_support_emails(df)
        
        # Add analysis columns
        processed_df['sentiment'] = processed_df.apply(
            lambda row: self.analyze_sentiment(f"{row['subject']} {row['body']}"), axis=1
        )
        
        processed_df['priority'] = processed_df.apply(
            lambda row: self.detect_priority(row['subject'], row['body']), axis=1
        )
        
        processed_df['category'] = processed_df.apply(
            lambda row: self.categorize_email(row['subject'], row['body']), axis=1
        )
        
        processed_df['contact_info'] = processed_df['body'].apply(self.extract_contact_info)
        
        # Sort by priority (urgent first) and date
        processed_df['priority_score'] = processed_df['priority'].map({'urgent': 1, 'normal': 0})
        processed_df = processed_df.sort_values(['priority_score', 'sent_date'], ascending=[False, False])
        
        return processed_df
