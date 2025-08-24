import os
import base64
import re
import json
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def authenticate_gmail_api():
    """Authenticate and return Gmail API service."""
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('gmail', 'v1', credentials=creds)
    return service


def fetch_new_emails(max_results=5):
    """Fetch latest emails from Gmail."""
    service = authenticate_gmail_api()
    results = service.users().messages().list(userId='me', maxResults=max_results).execute()
    messages = results.get('messages', [])

    emails = []
    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()

        headers = msg_data['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), "(No Subject)")
        body = ""

        if 'parts' in msg_data['payload']:
            for part in msg_data['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    body = base64.urlsafe_b64decode(part['body']['data']).decode("utf-8", errors="ignore")
                    break
        else:
            body = base64.urlsafe_b64decode(msg_data['payload']['body'].get('data', '')).decode("utf-8", errors="ignore")

        links = re.findall(r'(https?://\S+)', body)

        emails.append({
            "subject": subject,
            "body": body[:200],
            "links": links
        })

    return emails


def fetch_new_emails_for_portia():
    """Format fetched emails for Portia dataset."""
    emails = fetch_new_emails()
    dataset = []

    for email in emails:
        dataset.append({
            "email_text": f"{email['subject']} - {email['body']}",
            "url": email['links'][0] if email['links'] else "",
            "label": "unknown"
        })

    dataset_json = json.dumps(dataset, indent=2)
    return dataset_json
