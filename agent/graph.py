# Import tool functions that call the MCP server
from agent.tools import mcp_lookup_ip, mcp_virustotal, mcp_whois 

# Import the RAG querying function
from rag_system.query_rag import query_rag

# Import the report formatting function
from agent.report_generator import generate_report

import json # For potentially pretty-printing JSON results in the RAG query

def investigate_ioc(ioc: str):
    """
    Orchestrates the investigation of an Indicator of Compromise (IOC).

    Args:
        ioc: The indicator (IP address or domain) to investigate.

    Returns:
        A formatted string report summarizing the findings.
    """
    print(f"\n--- Starting Investigation for IOC: {ioc} ---")

    # --- Node 1: Gather Initial Data using MCP Tools ---
    print("[Node 1] Querying MCP server tools...")
    ip_info = mcp_lookup_ip(ioc)
    vt_info = mcp_virustotal(ioc)
    whois_info = mcp_whois(ioc) 
    # print(f"  IPInfo: {'OK' if ip_info.get('ok') else 'Error'}")
    # print(f"  VirusTotal: {'OK' if vt_info.get('ok') else 'Error'}")

    # --- Simple Decision Point (Placeholder Logic) ---
    print("[Decision] Analyzing tool results...")
    decision_text = ''
    try:
        # Basic check: Look for positive detections in VirusTotal data if available
        if vt_info.get('ok') and isinstance(vt_info.get('data'), dict):
            attributes = vt_info['data'].get('data', {}).get('attributes', {})
            stats = attributes.get('last_analysis_stats', {})
            if stats.get('malicious', 0) > 0 or stats.get('suspicious', 0) > 0:
                decision_text = ('VirusTotal indicates potentially malicious or suspicious indicators. '
                                 'Recommend further analysis and potential blocking.')
            elif stats.get('harmless', 0) > 5: # Arbitrary threshold for "likely harmless"
                 decision_text = 'VirusTotal analysis suggests the IOC is likely harmless based on multiple engine votes.'
            else:
                 decision_text = 'VirusTotal data retrieved but shows no definitive malicious indicators. Proceeding with RAG.'
        elif vt_info.get('ok') and not isinstance(vt_info.get('data'), dict):
             decision_text = f'VirusTotal returned unexpected data format: {str(vt_info.get("data"))[:100]}...' # Avoid printing huge text blobs
        else:
             decision_text = 'Could not retrieve definitive verdict from VirusTotal; performing RAG context enrichment.'
    except Exception as e:
        print(f"  Error during decision logic: {e}")
        decision_text = f"Error processing tool results: {e}. Proceeding with RAG."

    print(f"  Decision: {decision_text}")

    # --- Node 2: Enrich with RAG Context ---
    print("[Node 2] Querying RAG system for context...")
    
    # Prepare data for RAG query (convert dicts to strings for the LLM)
    ip_info_str = json.dumps(ip_info, indent=2) if isinstance(ip_info, dict) else str(ip_info)
    vt_info_str = json.dumps(vt_info, indent=2) if isinstance(vt_info, dict) else str(vt_info)
    whois_info_str = json.dumps(whois_info, indent=2) if isinstance(whois_info, dict) else str(whois_info)

    rag_query = (
        f"Provide cybersecurity context and threat intelligence analysis for the following IOC: {ioc}.\n\n"
        f"Collected Data:\n"
        f"IP Info:\n{ip_info_str}\n\n"
        f"VirusTotal Info:\n{vt_info_str}\n\n"
        f"WHOIS Info:\n{whois_info_str}\n\n"
        f"Initial Assessment based on tools: {decision_text}\n\n"
        f"Based on your knowledge base (including MITRE ATT&CK and threat reports), what threat actors, "
        f"malware, or TTPs might be associated with this IOC or pattern? What are the recommended next steps or mitigations?"
    )
    
    rag_result = query_rag(rag_query)

    # --- Node 3: Generate Final Report ---
    print("[Node 3] Generating final report...")
    report = generate_report(
        ioc=ioc, 
        ip_info=ip_info, # Pass original data for structured report
        vt_info=vt_info,
        whois_info=whois_info, # Pass original data for structured report
        rag_text=rag_result, 
        decision_text=decision_text
    )
    
    print("--- Investigation Complete ---")
    return report