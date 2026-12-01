"""
Configuration file for Campus Event Q&A Assistant.
Handles loading the system prompt from prompt.txt file.
"""

from pathlib import Path


def load_system_prompt() -> str:
    """Load the system prompt from prompt.txt file."""
    prompt_path = Path(__file__).resolve().parent.parent / "prompt.txt"
    try:
        return prompt_path.read_text(encoding="utf-8").strip()
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            "Campus event system prompt not found at {}".format(prompt_path)
        ) from exc


def get_system_prompt() -> str:
    """Get the system prompt with user query placeholder."""
    return load_system_prompt()


SYSTEM_PROMPT = get_system_prompt()
