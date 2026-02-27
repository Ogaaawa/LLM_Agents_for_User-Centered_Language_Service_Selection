import json
from agent import SelectionAgent

# --- Configuration ---
# Specify the relative paths to the data directory
SERVICE_FILEPATH = "../data/service_QoS_information.txt"
SHOT_EXAMPLE_FILEPATH = "../data/Few-Shot_example.json"
# ---------------------

def get_user_input() -> str:
    """Accepts user requests from the console."""
    print("Please enter your request: ", end="")
    return input().strip()

def main():
    """
    The entry point of the program.
    Controls the overall processing flow.
    """
    try:
        # 1. Get user request
        user_request = get_user_input()
        if not user_request:
            print("No request entered. Exiting.")
            return

        # 2. Initialize the agent and perform service selection
        print("\nSelecting services...")
        agent = SelectionAgent(
            service_filepath=SERVICE_FILEPATH,
            shot_example_filepath=SHOT_EXAMPLE_FILEPATH
        )
        result_text = agent.select_service(user_request)

        # 3. Format and display the results
        print("\n--- Selection Result ---")
        try:
            # Convert the JSON string to a Python object for pretty printing
            result_json = json.loads(result_text)
            print(json.dumps(result_json, indent=2, ensure_ascii=False))
        except json.JSONDecodeError:
            # If it cannot be parsed as JSON, print the raw text
            print(result_text)

    except Exception as e:
        print(f"\n[FATAL_ERROR] An unexpected error occurred during processing: {e}")

if __name__ == "__main__":
    main()
