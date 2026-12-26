import os
import re
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse
from telethon import TelegramClient, events
from telethon.sessions import StringSession


# --- CONFIGURATION (Set these in your hosting platform's Environment Variables) ---
API_ID = int(os.environ.get("API_ID", 123456))          # Get from my.telegram.org
API_HASH = os.environ.get("API_HASH", "your_api_hash")  # Get from my.telegram.org
STRING_SESSION = os.environ.get("STRING_SESSION")

# Channels to monitor (Use channel usernames like '@channelname' or numeric IDs like -100123456789)
SOURCE_CHANNELS = ['-1001241952303','-1001177637433','-1005930565025'] 

# Your destination channel where modified deals will be posted
DESTINATION_CHANNEL = '-1006114854495'

# Your Amazon Affiliate Tag
AFFILIATE_TAG = 'lowestdeals09-21'  # Replace with your actual affiliate tag

# Initialize the Telethon client
client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)

def convert_to_affiliate(url):
    """Replaces existing Amazon affiliate tags with your own, or adds yours."""
    parsed = urlparse(url)
    # Check if the link is an Amazon link
    if 'amazon.' in parsed.netloc or 'amzn.' in parsed.netloc:
        query_params = parse_qs(parsed.query)
        query_params['tag'] = [AFFILIATE_TAG]  # Overwrite or add your tag
        new_query = urlencode(query_params, doseq=True)
        return urlunparse(parsed._replace(query=new_query))
    return url

def process_text(text):
    """Finds all URLs in the message and updates Amazon links."""
    if not text:
        return text
    url_pattern = r'(https?://[^\s]+)'
    return re.sub(url_pattern, lambda match: convert_to_affiliate(match.group(0)), text)

@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):
    message = event.message
    updated_text = process_text(message.text)
    
    # Send as a new message (without the "Forwarded from" header)
    if message.media:
        await client.send_file(DESTINATION_CHANNEL, file=message.media, caption=updated_text)
    else:
        await client.send_message(DESTINATION_CHANNEL, updated_text)

print("Deal-bot is running and monitoring channels...")
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")
        def do_HEAD(self):
        pass
        def log_message(self, format, *args):

threading.Thread(
    target=lambda: HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), HealthCheckHandler).serve_forever(),
    daemon=True
).start()

client.start()
client.run_until_disconnected()
