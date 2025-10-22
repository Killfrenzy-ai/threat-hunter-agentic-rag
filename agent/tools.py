import requests
from agent.config import MCP_SERVER_URL

def mcp_lookup_ip(ip: str):
    try:
        r = requests.get(f"{MCP_SERVER_URL}/lookup/ip", params={"ip": ip}, timeout=15)
        return r.json()
    except Exception as e:
        return {"ok": False, "error": str(e)}

def mcp_virustotal(ip: str):
    try:
        r = requests.get(f"{MCP_SERVER_URL}/lookup/virustotal", params={"ip": ip}, timeout=20)
        return r.json()
    except Exception as e:
        return {"ok": False, "error": str(e)}

def mcp_whois(target: str):
    try:
        r = requests.get(f"{MCP_SERVER_URL}/lookup/whois", params={"domain_or_ip": target}, timeout=20)
        return r.json()
    except Exception as e:
        return {"ok": False, "error": str(e)}
