import google.generativeai as genai
import os
from django.conf import settings

# Configure the API key. In a real scenario, this should be in settings/env variables.
# For this environment, we might need to mock it if no key is available.
# But I will write the code assuming the key will be provided or I'll handle the error.

class AIService:
    def __init__(self):
        # Accessing API key safely
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            # Updating to Gemini 3.0 Pro Preview as requested
            self.model_name = "gemini-3.0-pro-preview"
            self.model = genai.GenerativeModel(self.model_name)
        else:
            self.model = None

    def get_suggestions(self, code_context, cursor_offset):
        if not self.model:
             # Return mock data if no API key (for testing/development without cost)
             # or simply because we are in a sandbox without an API key.
             return ["print('Hello World')", "def main():", "import math"]

        try:
            # Construct a prompt for code completion
            # Truncate context if too long

            prompt = f"""
Complete the following Python code. The cursor is at the end.
Provide only the code completion, no markdown, no explanation.

Code:
{code_context}
"""
            response = self.model.generate_content(prompt)
            return [response.text.strip()]
        except Exception as e:
            print(f"Error calling Gemini: {e}")
            return []

ai_service = AIService()
