import requests
from mcp_server.config import IPINFO_API_KEY

def lookup_ip(ip: str):
    """Return basic IP metadata using ipinfo.io (no key needed for small queries)."""
    try:
        r = requests.get(f"https://ipinfo.io/{ip}?token={IPINFO_API_KEY}/json", timeout=10)
        return {"ok": True, "source": "ipinfo", "data": r.json()}
    except Exception as e:
        return {"ok": False, "error": str(e)}