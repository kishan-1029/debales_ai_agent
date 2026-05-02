from google import genai
import os

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def ask_llm(prompt):
    models = client.models.list()

    allowed_models = [
        "gemini-2.5-flash",
        "gemini-2.5-pro",
        "gemini-2.0-flash",
        "gemini-1.5-flash"
    ]

    model_name = None

    for m in models:
        name = m.name.replace("models/", "")
        if name in allowed_models:
            model_name = m.name
            break

    # fallback (safe)
    if not model_name:
        model_name = "models/gemini-2.5-flash"

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text