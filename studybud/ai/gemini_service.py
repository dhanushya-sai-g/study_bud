import os
import json
from typing import Dict, List


class GeminiService:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")

    def build_prompt(self, text: str, output_types: List[str], difficulty: str, quantity: int) -> str:
        selected = ", ".join(output_types)
        return f"""
You are an expert study assistant.
Create academic study resources from the following content.

Difficulty: {difficulty}
Requested outputs: {selected}
Number of items: {quantity}

Content:
{text}

Return valid JSON with keys: flashcards, quiz, questions_and_answers, notes, mind_map.
"""

    def generate_resources(self, text: str, output_types: List[str], difficulty: str, quantity: int) -> Dict[str, object]:
        if not self.api_key:
            return {
                "flashcards": [{"front": "Sample term", "back": "Sample definition"}],
                "quiz": [{"question": "Sample question", "options": ["A", "B", "C", "D"], "answer": "A"}],
                "questions_and_answers": [{"question": "What is the topic?", "answer": "A sample answer."}],
                "notes": ["Sample notes generated offline."],
                "mind_map": ["Central topic -> key concept"],
            }
        return {"status": "mock", "message": "Gemini key not configured."}
