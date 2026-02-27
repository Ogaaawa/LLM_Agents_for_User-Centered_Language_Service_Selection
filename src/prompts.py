# A template defining the basic structure of the prompt.
# Information will be embedded later using the .format() method.
BASE_PROMPT_TEMPLATE = """
# Few-Shot Examples (Service selection examples)
# The service selection example shows a heuristic policy for mapping keywords in user requests to QoS evaluation. Apply this learned policy to the inference step.
{shot_info}
---
# Service QoS Information (selected from {service_info})
{service_info}
---
# User request
# Apply the learned policy to this user request.
{user_request}
---
## Step 1: Function Requirement Analysis
# Analyze user requirements, identify and structure functional requirements 
...
## Step 2: Evaluation QoS
# Based on the QoS requirements identified with reference to the Few-Shot case study, determine the QoS requirements  that should be most important in this task
...
## Step 3: Candidate Selection
# Refer to the Service QoS information, be sure to adhere to the QoS requirements set in Step 2, and narrow down the optimal service
...
## Step 4: Final decision
# Judge the investigation results of Step 3, and select the final service selection
... 


# Output Format (in JSON)
    {{
        "reasoning_steps": [
            "[Step 1] Function Requirement Analysis:",
            "[Step 2] Evaluation QoS:",
            "[Step 3] Candidate Selection:",
            "[Step 4] Final decision:"
        ],
        "final_selection": {{
           "selected_services": "the final service names here, separated by commas"
        }}
    }}
"""

SYSTEM_PROMPT = "You are an expert in IT service selection."

def build_prompt(user_request: str, shot_info: str, service_info: str) -> tuple[str, str]:
    """
    Builds the system and user prompts for the LLM based on the provided information.

    Args:
        user_request (str): The user's request text.
        shot_info (str): The formatted few-shot examples.
        service_info (str): The formatted service information.

    Returns:
        tuple[str, str]: A tuple containing (system_prompt, user_prompt).
    """
    user_prompt = BASE_PROMPT_TEMPLATE.format(
        shot_info=shot_info,
        service_info=service_info,
        user_request=user_request
    )
    return SYSTEM_PROMPT, user_prompt
