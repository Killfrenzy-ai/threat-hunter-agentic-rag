import requests
from mcp_server.config import VIRUSTOTAL_API_KEY


VT_BASE = "https://www.virustotal.com/api/v3"


def virustotal_lookup_ip(ip: str):
    if not VIRUSTOTAL_API_KEY:
        return {"ok": False, "error": "Missing VIRUSTOTAL_API_KEY"}
    try:
        headers = {"x-apikey": VIRUSTOTAL_API_KEY}
        r = requests.get(f"{VT_BASE}/ip_addresses/{ip}", headers=headers, timeout=15)
        return {"ok": True, "source": "virustotal", "data": r.json()}
    except Exception as e:
        return {"ok": False, "error": str(e)}