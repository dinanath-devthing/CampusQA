import os
from typing import Optional
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError
from utils.config import SYSTEM_PROMPT

load_dotenv()

MODEL_NAME = "gemini-2.5-flash"


class LLMClient:
    """Client for interacting with Gemini API for campus event Q&A."""
    
    def __init__(self, api_key: Optional[str] = None):
        if api_key is not None:
            self.api_key = api_key.strip() if api_key else None
        else:
            environment_key = os.getenv("GEMINI_API_KEY")
            self.api_key = environment_key.strip() if environment_key else None
        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY not found in environment variables."
            )
        self.client = genai.Client(api_key=self.api_key)
    
    def call_api(self, user_query: str) -> str:
        """Call Gemini API with system prompt and user query."""
        full_prompt = SYSTEM_PROMPT.replace("{user_query}", user_query)
        response = self.client.models.generate_content(
            model=MODEL_NAME,
            contents=full_prompt,
        )
        response_text = getattr(response, "text", None)
        if not response_text or not response_text.strip():
            return "I didn't receive a valid response. Please try again."
        return response_text.strip()


def answer_student_query(query: str) -> str:
    """Answer a student's query about campus events."""
    try:
        return LLMClient().call_api(query)
    except Exception as exc:
        return "Sorry, I encountered an error: {}".format(exc)


def main():
    """Run an interactive Campus Event Q&A session."""
    print("Campus Event Q&A Assistant")
    print("Ask about campus events, or type 'quit' or 'exit' to stop.")
    while True:
        try:
            query = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if query.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break
        if not query:
            continue
        print("Assistant: {}".format(answer_student_query(query)))


if __name__ == "__main__":
    main()
