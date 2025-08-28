import os
import requests
import json

# Credentials are loaded from Vercel's environment variables
AISENSY_API_KEY = os.getenv("AISENSY_API_KEY")

def send_whatsapp_message(recipient_number, message_body, campaign_name):
    """Sends a WhatsApp message using AiSensy."""
    if not AISENSY_API_KEY:
        print("AiSensy API key is not configured.")
        return False

    if not campaign_name:
        print("AiSensy campaign name is not provided.")
        return False

    url = "https://api.aisensy.com/v1/messages/campaign"

    payload = {
        "apiKey": AISENSY_API_KEY,
        "campaignName": campaign_name,
        "destination": recipient_number,
        "userName": "User", # Assuming a generic user name
        "templateParams": [
            message_body
        ]
    }
    headers = {
        'Content-Type': 'application/json'
    }

    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)

        print(f"WhatsApp message sent to {recipient_number} via AiSensy campaign '{campaign_name}'.")
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error sending WhatsApp to {recipient_number} via AiSensy: {e}")
        return False