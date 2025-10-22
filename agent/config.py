from dotenv import load_dotenv
import os
from pathlib import Path


load_dotenv()


GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
MCP_SERVER_URL = os.getenv('MCP_SERVER_URL', 'http://127.0.0.1:8000')