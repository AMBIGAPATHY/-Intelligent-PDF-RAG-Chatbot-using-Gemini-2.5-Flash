from google import genai
from google.genai.types import GenerateContentConfig
from config import settings

client = genai.Client(api_key=settings.gemini_api_key)

def ask_gemini(prompt):
    config = GenerateContentConfig(
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens,
    )

    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=prompt,
        config=config,
    )

    return response.text