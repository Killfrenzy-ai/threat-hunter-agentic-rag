import streamlit as st
import sys
import os
import time

# Ensure the project root directory is in the Python path
# This allows imports like 'from agent.graph import investigate_ioc'
# when Streamlit runs this script from the 'ui' directory.
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import the main investigation function after modifying sys.path
try:
    from agent.graph import investigate_ioc
except ImportError as e:
    st.error(f"Failed to import agent components: {e}")
    st.error("Please ensure the project structure is correct, the virtual environment is active, "
             "and all dependencies (including ollama, langchain-community) are installed.")
    st.stop() # Stop execution if core components can't be imported

# --- Streamlit App Layout ---

st.set_page_config(page_title="Threat Hunter Agent", layout="wide")

st.title("🕵️ Threat Hunter Agent")
st.caption("Investigate Indicators of Compromise (IOCs) using local AI and external tools.")

# Input field for the IOC
ioc_input = st.text_input(
    "Enter an IP Address or Domain Name:",
    placeholder="e.g., 8.8.8.8 or example.com",
    key="ioc_input_field" # Assign a key for potential state management
)

# Investigation button
investigate_button = st.button("Investigate IOC", type="primary")

# --- Logic to run investigation ---

if investigate_button and ioc_input:
    # Basic input validation
    if len(ioc_input) < 3: # Arbitrary minimum length
        st.warning("Please enter a valid IP address or domain name.")
    else:
        st.info(f"Starting investigation for: {ioc_input}")
        
        # Show a spinner while the investigation runs
        with st.spinner("🧠 Agent is thinking... Querying tools and RAG system..."):
            try:
                start_time = time.time()
                # Call the core investigation function
                report = investigate_ioc(ioc_input)
                end_time = time.time()
                
                st.success(f"Investigation complete in {end_time - start_time:.2f} seconds.")
                
                # Display the report in a code block for fixed-width font and scrolling
                st.subheader("Investigation Report:")
                st.code(report, language=None) # Use None for plain text
                
            except ImportError as e:
                 # Catch potential import errors related to Ollama/dependencies during runtime
                 st.error(f"An ImportError occurred: {e}")
                 st.error("This might be due to missing dependencies.")
                 st.error("Ensure Ollama is installed and running, and all packages from setup.sh are installed.")
                 st.error("Try running: pip install ollama langchain-community")
            except Exception as e:
                st.error(f"An unexpected error occurred during the investigation:")
                st.exception(e) # Displays the full traceback within Streamlit

elif investigate_button and not ioc_input:
    st.warning("Please enter an IOC before clicking 'Investigate IOC'.")