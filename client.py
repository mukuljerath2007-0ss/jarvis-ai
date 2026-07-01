from google import genai

client = genai.Client(
    api_key="your_news_api"
)

def aiProcess(command):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=command
        )

        return response.text

    except Exception as e:
        return f"Error: {e}"