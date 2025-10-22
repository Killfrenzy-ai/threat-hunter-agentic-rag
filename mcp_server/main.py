from fastapi import FastAPI, Query
from mcp_server.tools.ip_lookup import lookup_ip
from mcp_server.tools.whois_lookup import whois_lookup
from mcp_server.tools.virustotal_lookup import virustotal_lookup_ip
from mcp_server.config import check_keys


app = FastAPI(title="MCP - SOC Analyst Toolbox")


@app.on_event("startup")
async def startup_event():
    missing = check_keys()
    if missing:
        app.extra["missing_keys"] = missing
    else:
        app.extra["missing_keys"] = []


@app.get("/")
async def home():
    return {"status": "ok", "missing_keys": app.extra.get("missing_keys", [])}


@app.get("/lookup/ip")
async def ip_lookup(ip: str = Query(..., description="IP address to lookup")):
    return lookup_ip(ip)


@app.get("/lookup/whois")
async def whois(domain_or_ip: str = Query(...)):
    return whois_lookup(domain_or_ip)


@app.get("/lookup/virustotal")
async def vt_ip_lookup(ip: str = Query(...)):
    return virustotal_lookup_ip(ip)