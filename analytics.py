# analytics.py
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

class AnalyticsDashboard:
    def __init__(self, df):
        self.df = df
    
    def get_summary_stats(self):
        """Get summary statistics"""
        total_emails = len(self.df)
        urgent_emails = len(self.df[self.df['priority'] == 'urgent'])
        
        # Emails in last 24 hours
        yesterday = datetime.now() - timedelta(days=1)
        recent_emails = len(self.df[self.df['sent_date'] >= yesterday])
        
        # Sentiment distribution
        sentiment_counts = self.df['sentiment'].value_counts()
        
        return {
            'total_emails': total_emails,
            'urgent_emails': urgent_emails,
            'recent_emails': recent_emails,
            'resolved_emails': total_emails,  # Assuming all processed emails are resolved
            'pending_emails': 0,
            'sentiment_distribution': sentiment_counts
        }
    
    def create_priority_chart(self):
        """Create priority distribution chart"""
        priority_counts = self.df['priority'].value_counts()
        
        fig = px.pie(
            values=priority_counts.values,
            names=priority_counts.index,
            title="Email Priority Distribution",
            color_discrete_map={'urgent': '#ff4444', 'normal': '#44ff44'}
        )
        return fig
    
    def create_sentiment_chart(self):
        """Create sentiment analysis chart"""
        sentiment_counts = self.df['sentiment'].value_counts()
        
        fig = px.bar(
            x=sentiment_counts.index,
            y=sentiment_counts.values,
            title="Sentiment Analysis Distribution",
            color=sentiment_counts.index,
            color_discrete_map={
                'positive': '#00ff00',
                'neutral': '#ffff00',
                'negative': '#ff0000'
            }
        )
        return fig
    
    def create_category_chart(self):
        """Create category distribution chart"""
        category_counts = self.df['category'].value_counts()
        
        fig = px.bar(
            x=category_counts.values,
            y=category_counts.index,
            orientation='h',
            title="Email Categories Distribution"
        )
        return fig
    
    def create_timeline_chart(self):
        """Create email timeline chart"""
        daily_counts = self.df.groupby(self.df['sent_date'].dt.date).size()
        
        fig = px.line(
            x=daily_counts.index,
            y=daily_counts.values,
            title="Email Volume Over Time",
            markers=True
        )
        return fig
