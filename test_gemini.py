
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

models_to_test = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite"
]

for model in models_to_test:
    print(f"\nTesting model: {model}")

    try:
        response = client.models.generate_content(
            model=model,
            contents="Reply with exactly: Gemini API working"
        )

        print("SUCCESS:", response.text)

    except Exception as error:
        print("FAILED:", type(error).__name__)
        print("Details:", error)
