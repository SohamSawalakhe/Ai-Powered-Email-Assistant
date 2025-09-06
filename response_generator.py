# response_generator.py
import json
from datetime import datetime

class ResponseGenerator:
    def __init__(self):
        self.knowledge_base = {
            'login': {
                'solutions': [
                    "Try clearing your browser cache and cookies",
                    "Reset your password using the 'Forgot Password' link",
                    "Check if your account is temporarily locked"
                ],
                'response_template': """Dear {sender},

Thank you for contacting our support team regarding your login issue.

I understand how frustrating it can be when you cannot access your account. Let's get this resolved quickly for you.

Here are the steps to resolve your login issue:
1. {solutions}

If these steps don't resolve the issue, please let me know and I'll escalate this to our technical team immediately.

Best regards,
Support Team"""
            },
            
            'billing': {
                'solutions': [
                    "Review your billing statement for any discrepancies",
                    "Contact our billing department for refund processing",
                    "Check if duplicate charges occurred due to system error"
                ],
                'response_template': """Dear {sender},

Thank you for reaching out about your billing concern.

I sincerely apologize for any inconvenience caused by the billing issue. This is certainly not the experience we want our valued customers to have.

I'm taking immediate action to:
1. {solutions}

You can expect a resolution within 24-48 hours. I'll personally follow up to ensure this is resolved to your satisfaction.

Best regards,
Support Team"""
            },
            
            'technical': {
                'solutions': [
                    "Check our API documentation for integration guidelines",
                    "Verify your API credentials and endpoints",
                    "Test with our sandbox environment first"
                ],
                'response_template': """Dear {sender},

Thank you for your technical inquiry.

I'd be happy to help you with your integration requirements. 

Here's how we can assist:
1. {solutions}

Our technical team is available for a consultation call if needed. Please let me know your preferred time.

Best regards,
Technical Support Team"""
            },
            
            'account': {
                'solutions': [
                    "Check your spam/junk folder for verification emails",
                    "Resend verification email from your account settings",
                    "Contact support for manual account verification"
                ],
                'response_template': """Dear {sender},

Thank you for contacting us about your account verification.

I understand the importance of getting your account verified quickly. Let me help you with this:

1. {solutions}

Your account security is our priority, and I'll ensure this is resolved promptly.

Best regards,
Account Support Team"""
            },
            
            'general': {
                'solutions': [
                    "Review our help documentation and FAQ section",
                    "Contact the appropriate department for specialized assistance",
                    "Schedule a consultation call with our team"
                ],
                'response_template': """Dear {sender},

Thank you for reaching out to our support team.

I appreciate you taking the time to contact us. Here's how I can help:

1. {solutions}

Please don't hesitate to reach out if you need any additional assistance.

Best regards,
Support Team"""
            }
        }
    
    def generate_response(self, email_row):
        """Generate contextual response based on email category and sentiment"""
        category = email_row['category']
        sentiment = email_row['sentiment']
        sender_email = email_row['sender']
        sender_name = sender_email.split('@')[0].title()
        
        # Get appropriate template and solutions
        template_data = self.knowledge_base.get(category, self.knowledge_base['general'])
        solutions = '. '.join(template_data['solutions'])
        
        # Customize based on sentiment
        if sentiment == 'negative':
            # Add empathetic language for frustrated customers
            empathy_phrases = [
                "I sincerely apologize for the frustration this has caused.",
                "I understand how important this is to you.",
                "Let me personally ensure this gets resolved quickly."
            ]
            solutions = empathy_phrases[0] + " " + solutions
        
        # Generate response
        response = template_data['response_template'].format(
            sender=sender_name,
            solutions=solutions
        )
        
        return response
    
    def batch_generate_responses(self, processed_df):
        """Generate responses for all emails"""
        processed_df['ai_response'] = processed_df.apply(
            lambda row: self.generate_response(row), axis=1
        )
        return processed_df
