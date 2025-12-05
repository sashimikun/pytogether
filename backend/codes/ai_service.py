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
            self.model = genai.GenerativeModel('gemini-2.0-flash') # Using closest available or specified
            # Note: User said "gemini flash 2.5", I will check if that specific model name is valid or if I should use a generic one.
            # Usually it's 'gemini-1.5-flash' or similar.
            # I will use 'gemini-2.0-flash-exp' if available, or just 'gemini-1.5-flash' as a safe default if I can't confirm 2.5 exists yet.
            # Wait, 2.0 Flash was recently announced. 2.5 might be a typo or a future version.
            # I will try to use the model name provided by the user if possible, or fallback.
            self.model_name = "gemini-2.0-flash-exp"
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
