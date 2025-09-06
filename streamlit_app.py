# streamlit_app.py
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import sys
import os

# Import our custom modules
from email_processor import EmailProcessor
from response_generator import ResponseGenerator
from analytics import AnalyticsDashboard

# Page configuration
st.set_page_config(
    page_title="AI-Powered Email Assistant",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}

.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #1f77b4;
}

.urgent-email {
    background-color: #ffebee;
    border-left: 4px solid #f44336;
    padding: 1rem;
    margin: 0.5rem 0;
    border-radius: 0.25rem;
}

.normal-email {
    background-color: #e8f5e8;
    border-left: 4px solid #4caf50;
    padding: 1rem;
    margin: 0.5rem 0;
    border-radius: 0.25rem;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_sample_data():
    """Load sample email data"""
    data = '''sender,subject,body,sent_date
eve@startup.io,Help required with account verification,"Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",2025-08-19 00:58:09
diana@client.co,General query about subscription,"Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",2025-08-25 00:58:09
eve@startup.io,Immediate support needed for billing error,"Hello, I wanted to understand the pricing tiers better. Could you share a detailed breakdown?",2025-08-20 12:58:09
alice@example.com,Urgent request: system access blocked,"Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",2025-08-21 21:58:09
eve@startup.io,Question: integration with API,"Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",2025-08-20 04:58:09
alice@example.com,Critical help needed for downtime,"Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",2025-08-18 08:58:09
diana@client.co,Help required with account verification,There is a billing error where I was charged twice. This needs immediate correction.,2025-08-20 19:58:09
diana@client.co,Support needed for login issue,I am facing issues with verifying my account. The verification email never arrived. Can you assist?,2025-08-23 06:58:09
alice@example.com,General query about subscription,"Our servers are down, and we need immediate support. This is highly critical.",2025-08-26 02:58:09
alice@example.com,Help required with account verification,"Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",2025-08-21 13:58:09
diana@client.co,Support needed for login issue,"Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",2025-08-26 15:58:09
alice@example.com,Help required with account verification,"Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",2025-08-24 05:58:09
eve@startup.io,Critical help needed for downtime,"Our servers are down, and we need immediate support. This is highly critical.",2025-08-21 19:58:09
alice@example.com,Query about product pricing,There is a billing error where I was charged twice. This needs immediate correction.,2025-08-24 13:58:09
alice@example.com,General query about subscription,I am facing issues with verifying my account. The verification email never arrived. Can you assist?,2025-08-26 01:58:09
alice@example.com,Immediate support needed for billing error,"Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",2025-08-19 07:58:09
charlie@partner.org,Help required with account verification,"This is urgent – our system is completely inaccessible, and this is affecting our operations.",2025-08-18 00:58:09
diana@client.co,Request for refund process clarification,Could you clarify the steps involved in requesting a refund? I submitted one last week but have no update.,2025-08-22 17:58:09
eve@startup.io,Query about product pricing,"Our servers are down, and we need immediate support. This is highly critical.",2025-08-22 09:58:09
bob@customer.com,Urgent request: system access blocked,"Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",2025-08-19 13:58:09'''
    
    from io import StringIO
    return pd.read_csv(StringIO(data), parse_dates=['sent_date'])

def main():
    # Header
    st.markdown('<h1 class="main-header">🤖 AI-Powered Email Assistant</h1>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("📧 Email Filters & Controls")
    
    # Load and process data
    raw_df = load_sample_data()
    
    # Initialize processors
    email_processor = EmailProcessor()
    response_generator = ResponseGenerator()
    
    # Process emails
    with st.spinner("🔄 Processing emails with AI..."):
        processed_df = email_processor.process_emails(raw_df)
        processed_df = response_generator.batch_generate_responses(processed_df)
    
    # Analytics dashboard
    analytics = AnalyticsDashboard(processed_df)
    stats = analytics.get_summary_stats()
    
    # Sidebar filters
    priority_filter = st.sidebar.selectbox(
        "Filter by Priority",
        ["All", "Urgent", "Normal"]
    )
    
    sentiment_filter = st.sidebar.selectbox(
        "Filter by Sentiment",
        ["All", "Positive", "Negative", "Neutral"]
    )
    
    category_filter = st.sidebar.selectbox(
        "Filter by Category",
        ["All"] + list(processed_df['category'].unique())
    )
    
    # Apply filters
    filtered_df = processed_df.copy()
    
    if priority_filter != "All":
        filtered_df = filtered_df[filtered_df['priority'] == priority_filter.lower()]
    
    if sentiment_filter != "All":
        filtered_df = filtered_df[filtered_df['sentiment'] == sentiment_filter.lower()]
    
    if category_filter != "All":
        filtered_df = filtered_df[filtered_df['category'] == category_filter.lower()]
    
    # Main dashboard
    st.markdown("## 📊 Dashboard Overview")
    
    # Metrics row
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Emails", stats['total_emails'])
    
    with col2:
        st.metric("Urgent Emails", stats['urgent_emails'])
    
    with col3:
        st.metric("Last 24h", stats['recent_emails'])
    
    with col4:
        st.metric("Resolved", stats['resolved_emails'])
    
    with col5:
        st.metric("Pending", stats['pending_emails'])
    
    # Charts section
    st.markdown("## 📈 Analytics & Insights")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.plotly_chart(analytics.create_priority_chart(), use_container_width=True)
        st.plotly_chart(analytics.create_category_chart(), use_container_width=True)
    
    with chart_col2:
        st.plotly_chart(analytics.create_sentiment_chart(), use_container_width=True)
        st.plotly_chart(analytics.create_timeline_chart(), use_container_width=True)
    
    # Email processing section
    st.markdown("## 📧 Email Processing & AI Responses")
    
    # Display processed emails
    for idx, email in filtered_df.iterrows():
        priority_class = "urgent-email" if email['priority'] == 'urgent' else "normal-email"
        
        with st.expander(
            f"{'🚨' if email['priority'] == 'urgent' else '📩'} "
            f"{email['subject']} - {email['sender']} "
            f"({email['sentiment'].title()} | {email['category'].title()})"
        ):
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("**📬 Original Email:**")
                st.markdown(f"**From:** {email['sender']}")
                st.markdown(f"**Subject:** {email['subject']}")
                st.markdown(f"**Date:** {email['sent_date']}")
                st.markdown(f"**Priority:** {email['priority'].upper()}")
                st.markdown(f"**Category:** {email['category'].title()}")
                st.markdown(f"**Sentiment:** {email['sentiment'].title()}")
                st.markdown("**Body:**")
                st.text_area("", email['body'], height=150, key=f"body_{idx}", disabled=True)
            
            with col2:
                st.markdown("**🤖 AI-Generated Response:**")
                st.text_area(
                    "AI Response (Editable)",
                    email['ai_response'],
                    height=400,
                    key=f"response_{idx}"
                )
                
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button(f"✅ Approve & Send", key=f"send_{idx}"):
                        st.success("✅ Response sent successfully!")
                
                with col_b:
                    if st.button(f"📝 Edit Response", key=f"edit_{idx}"):
                        st.info("💡 You can edit the response above and then approve.")
    
    # Export section
    st.markdown("## 💾 Export & Download")
    
    export_col1, export_col2, export_col3 = st.columns(3)
    
    with export_col1:
        if st.button("📊 Export Analytics"):
            csv = stats['sentiment_distribution'].to_csv()
            st.download_button(
                label="Download Analytics CSV",
                data=csv,
                file_name="email_analytics.csv",
                mime="text/csv"
            )
    
    with export_col2:
        if st.button("📧 Export Processed Emails"):
            csv = processed_df.to_csv(index=False)
            st.download_button(
                label="Download Processed Emails CSV",
                data=csv,
                file_name="processed_emails.csv",
                mime="text/csv"
            )
    
    with export_col3:
        if st.button("🤖 Export AI Responses"):
            responses_df = processed_df[['sender', 'subject', 'ai_response']]
            csv = responses_df.to_csv(index=False)
            st.download_button(
                label="Download AI Responses CSV",
                data=csv,
                file_name="ai_responses.csv",
                mime="text/csv"
            )

if __name__ == "__main__":
    main()
