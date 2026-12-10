
import os
from google import genai
from google.genai import types


class LLMService:

    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )

    def generate_response(self, messages):
        try:
            system_instruction = ""
            conversation_history = []

            for message in messages:
                role = message["role"]
                content = message["content"]

                if role == "system":
                    system_instruction = content

                elif role == "user":
                    conversation_history.append(
                        types.Content(
                            role="user",
                            parts=[types.Part(text=content)]
                        )
                    )

                elif role == "assistant":
                    conversation_history.append(
                        types.Content(
                            role="model",
                            parts=[types.Part(text=content)]
                        )
                    )

            response = self.client.models.generate_content(
                model=self.model,
                contents=conversation_history,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction
                )
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response")

            return response.text

        except Exception as exc:
            print("GEMINI API ERROR:", repr(exc))
            raise
