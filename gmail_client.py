"""
Gmail integration module for sending HTML email reports.
"""
import os
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

load_dotenv()

# Gmail API scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.send']


class GmailClient:
    """Client for sending emails via Gmail API."""
    
    def __init__(self):
        """Initialize Gmail client with OAuth2 credentials."""
        self.credentials_file = os.getenv('GMAIL_CREDENTIALS_FILE', 'credentials.json')
        self.token_file = os.getenv('GMAIL_TOKEN_FILE', 'token.json')
        self.recipient_email = os.getenv('RECIPIENT_EMAIL')
        
        if not self.recipient_email:
            raise ValueError("RECIPIENT_EMAIL not found in environment variables")
        
        self.creds = self._get_credentials()
        self.service = build('gmail', 'v1', credentials=self.creds)
        
        print("✅ Gmail client initialized successfully")
    
    def _get_credentials(self) -> Credentials:
        """
        Get or refresh Gmail API credentials.
        
        Returns:
            Valid Gmail API credentials
        """
        creds = None
        
        # Load existing token if available
        if os.path.exists(self.token_file):
            creds = Credentials.from_authorized_user_file(self.token_file, SCOPES)
        
        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("🔄 Refreshing Gmail credentials...")
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"Gmail credentials file '{self.credentials_file}' not found. "
                        "Please download it from Google Cloud Console."
                    )
                
                print("🔐 Starting OAuth2 authentication flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save credentials for next run
            with open(self.token_file, 'w') as token:
                token.write(creds.to_json())
            print("✅ Gmail credentials saved")
        
        return creds
    
    def create_message(
        self,
        subject: str,
        html_content: str,
        to_email: str = None
    ) -> dict:
        """
        Create an email message.
        
        Args:
            subject: Email subject
            html_content: HTML content for email body
            to_email: Recipient email (defaults to RECIPIENT_EMAIL from env)
            
        Returns:
            Dictionary containing the email message
        """
        to_email = to_email or self.recipient_email
        
        message = MIMEMultipart('alternative')
        message['to'] = to_email
        message['subject'] = subject
        
        # Attach HTML content
        html_part = MIMEText(html_content, 'html')
        message.attach(html_part)
        
        # Encode message
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        return {'raw': raw_message}
    
    def send_email(
        self,
        subject: str,
        html_content: str,
        to_email: str = None
    ) -> bool:
        """
        Send an HTML email via Gmail.
        
        Args:
            subject: Email subject
            html_content: HTML content for email body
            to_email: Recipient email (defaults to RECIPIENT_EMAIL from env)
            
        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            to_email = to_email or self.recipient_email
            print(f"📧 Sending email to {to_email}...")
            
            message = self.create_message(subject, html_content, to_email)
            
            sent_message = self.service.users().messages().send(
                userId='me',
                body=message
            ).execute()
            
            print(f"✅ Email sent successfully! Message ID: {sent_message['id']}")
            return True
            
        except HttpError as error:
            print(f"❌ An error occurred: {error}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")
            return False


if __name__ == "__main__":
    # Test the Gmail client
    client = GmailClient()
    
    test_html = """
    <html>
        <body>
            <h2>Test Email</h2>
            <p>This is a test email from the Product Analysis Workflow.</p>
            <p><strong>If you receive this, the Gmail integration is working!</strong></p>
        </body>
    </html>
    """
    
    client.send_email(
        subject="Test: Product Analysis Workflow",
        html_content=test_html
    )
