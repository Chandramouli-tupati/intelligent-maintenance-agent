import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError
from models import ComplaintClassification
from prompt import classificationPrompt


load_dotenv()


def classify_complaint(complaint: str) -> ComplaintClassification:

    api_key = os.getenv("GEMINI_API_KEY")
    model_name = os.getenv("GEMINI_MODEL")

    if not api_key or not model_name:
        raise ValueError("Gemini configuration is missing")

    client = genai.Client(api_key=api_key)
    try:
        response = client.models.generate_content(
            model=model_name,
            contents=complaint,
            config=types.GenerateContentConfig(
            system_instruction=classificationPrompt,
            response_mime_type="application/json",
            response_schema=ComplaintClassification,
    ),
        )
    except ServerError as error:
        raise RuntimeError(
        "Gemini service is currently unavailable."
        ) from error

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    result = ComplaintClassification.model_validate_json(
        response.text
    )

    return result