import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

class LLMClient:
    """
    A client to manage communication with the Large Language Model (LLM) API.
    """
    def __init__(self):
        """
        Constructor. Initializes the client by reading the API key from environment variables.
        """
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("Environment variable 'OPENAI_API_KEY' is not set.")
        self.client = OpenAI(api_key=api_key)

    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        """
        Generates a response from the LLM using the specified prompts.

        Args:
            system_prompt (str): The system prompt that defines the model's role.
            user_prompt (str): The user prompt containing specific instructions and information.

        Returns:
            str: The response text from the LLM.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=2048,
                temperature=0.1,
                response_format={"type": "json_object"}  # Enforce JSON output
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"[ERROR] An error occurred while calling the OpenAI API: {e}")
            raise
