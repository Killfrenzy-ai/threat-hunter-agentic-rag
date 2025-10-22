import argparse
import sys
import os

# Ensure the parent directory (project root) is in the Python path
# This allows imports like 'from rag_system.query_rag import query_rag'
# from within the agent directory when running this script directly.
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import the main investigation function after potentially modifying sys.path
try:
    from agent.graph import investigate_ioc
except ImportError as e:
    print(f"Error importing investigate_ioc: {e}")
    print("Please ensure you are running this script from the project root directory,")
    print("or that the project structure is correct and the virtual environment is active.")
    sys.exit(1)

def main():
    """Parses command-line arguments and runs the investigation."""
    parser = argparse.ArgumentParser(
        description="Threat Hunter Agent: Investigate an Indicator of Compromise (IOC)."
    )
    parser.add_argument(
        'ioc', 
        help='The IP address or domain name to investigate.'
    )
    
    args = parser.parse_args()
    
    # Check if the IOC looks like a valid input (basic check)
    if not args.ioc or len(args.ioc) < 3: # Arbitrary minimum length
        print("Error: Please provide a valid IP address or domain name.")
        parser.print_help()
        sys.exit(1)
        
    print(f"Received IOC: {args.ioc}")
    
    # Run the investigation workflow
    try:
        report = investigate_ioc(args.ioc)
        print("\n" + report) # Add a newline before printing the report
    except ImportError as e:
         # Catch potential import errors related to Ollama/dependencies
         print(f"\n--- ERROR ---")
         print(f"An ImportError occurred: {e}")
         print("This might be due to missing dependencies.")
         print("Ensure Ollama is installed and running, and all packages from setup.sh are installed.")
         print("Try running: pip install ollama langchain-community")
         print("-------------")
    except Exception as e:
        print(f"\n--- An unexpected error occurred during investigation ---")
        print(f"Error: {e}")
        # You might want to add more detailed error logging here in a real application
        print("---------------------------------------------------------")

if __name__ == '__main__':
    main()