from textwrap import dedent
import json

def format_tool_output(data):
    """Helper function to format tool outputs nicely."""
    if isinstance(data, dict):
        # Pretty print JSON-like dictionaries
        # Special handling for WHOIS data which might be just text within the dict
        if data.get('source') == 'hackertarget_whois' and isinstance(data.get('data'), str):
             return data.get('data').strip() # Return the raw text if it's just a string
        return json.dumps(data, indent=2)
    elif isinstance(data, str):
        # Return strings directly, ensure leading/trailing whitespace is handled
        return data.strip()
    else:
        # Fallback for other types
        return str(data)

def generate_report(ioc, ip_info, vt_info, whois_info, rag_text, decision_text): # <-- Added whois_info parameter
    """
    Generates a formatted investigation report string.

    Args:
        ioc (str): The Indicator of Compromise investigated.
        ip_info (dict or str): Result from the IP lookup tool.
        vt_info (dict or str): Result from the VirusTotal lookup tool.
        whois_info (dict or str): Result from the WHOIS lookup tool. # <-- Added whois_info description
        rag_text (str): Contextual analysis text from the RAG system.
        decision_text (str): The initial assessment or decision made after tool checks.

    Returns:
        str: A formatted multi-line string report.
    """
    
    report = dedent(f"""
    ======================================
    === THREAT INVESTIGATION REPORT ===
    ======================================

    Indicator Investigated: {ioc}
    --------------------------------------

    Initial Assessment / Decision:
    --------------------------------------
    {decision_text if decision_text else 'N/A'}

    --------------------------------------
    Tool Findings (IP Lookup):
    --------------------------------------
    {format_tool_output(ip_info)}

    --------------------------------------
    Tool Findings (VirusTotal):
    --------------------------------------
    {format_tool_output(vt_info)}
    
    --------------------------------------
    Tool Findings (WHOIS):  # <-- Added WHOIS section
    --------------------------------------
    {format_tool_output(whois_info)}

    --------------------------------------
    RAG Contextual Analysis:
    --------------------------------------
    {rag_text if rag_text else 'No RAG context generated.'}

    --------------------------------------
    Recommended Actions (General):
    --------------------------------------
    - Review findings with SOC Tier 2/3 or Incident Response team.
    - If confirmed malicious based on VT data or RAG context:
        - Block the IP/domain at the firewall/proxy.
        - Hunt for internal systems communicating with the IOC using SIEM/EDR logs.
        - Check for related indicators (e.g., domains hosted on the same IP, file hashes dropped, WHOIS registrant info). # <-- Added WHOIS to recommendations
    - If inconclusive:
        - Continue monitoring the IOC.
        - Gather more intelligence from other sources if necessary (e.g., passive DNS, Shodan).
    - Correlate IOC with known threat actor TTPs identified in RAG analysis.

    ======================================
    === END OF REPORT ===
    ======================================
    """)
    
    return report

if __name__ == '__main__':
    # Example usage for testing the report format
    sample_ioc = "example.com"
    sample_ip = {"ok": True, "source": "ipinfo", "data": {"ip": "93.184.216.34", "city": "Norwell", "region": "Massachusetts", "country": "US"}}
    sample_vt = {"ok": True, "source": "virustotal", "data": {"data": {"attributes": {"last_analysis_stats": {"harmless": 70, "malicious": 0}}}}}
    sample_whois = {"ok": True, "source": "hackertarget_whois", "data": "Domain Name: EXAMPLE.COM\nRegistrar: Registrar Corp.\nCreation Date: 1995-08-14T04:00:00Z\n..."}
    sample_rag = "example.com is a domain used for documentation examples. It is generally considered harmless. No specific threat actors are associated with its direct use, but attackers might spoof it in phishing campaigns."
    sample_decision = "VirusTotal indicates harmless. WHOIS shows standard registration."

    test_report = generate_report(sample_ioc, sample_ip, sample_vt, sample_whois, sample_rag, sample_decision) # <-- Pass sample_whois
    print(test_report)