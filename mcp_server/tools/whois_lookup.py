import requests
from mcp_server.config import WHOIS_API_KEY

def whois_lookup(target: str):
    """Simple WHOIS via whoisxmlapi."""
    try:
        r = requests.get(f"https://www.whoisxmlapi.com/whoisserver/WhoisService?apiKey={WHOIS_API_KEY}&domainName={target}&outputFormat=JSON", timeout=10)
        return {"ok": True, "source": "whoisxmlapi", "data": r.json()}
    except Exception as e:
        return {"ok": False, "error": str(e)}