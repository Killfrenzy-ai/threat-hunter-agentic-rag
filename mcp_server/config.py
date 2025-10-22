from dotenv import load_dotenv
import os
from pathlib import Path


load_dotenv()


VIRUSTOTAL_API_KEY = os.getenv('VIRUSTOTAL_API_KEY')
SHODAN_API_KEY = os.getenv('SHODAN_API_KEY')
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
IPINFO_API_KEY = os.getenv('IPINFO_API_KEY')
WHOIS_API_KEY = os.getenv('WHOIS_API_KEY')

# Helper to report missing keys at runtime
def check_keys():
    missing = []
    for k in ['VIRUSTOTAL_API_KEY', 'GOOGLE_API_KEY']:
        if not globals().get(k):
            missing.append(k)
    return missing

if check_keys():
    raise ValueError(f"Missing required API keys: {', '.join(check_keys())}")

print("✅ All API keys loaded successfully")