import requests

API_KEY = "AIzaSyAKatwYgzMtoN55ppbTtgjGdVG61Bc-pDc"

def explain_prediction(text, result):

    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent?key={API_KEY}"

    prompt = f"""
    The email message is:
    {text}

    The spam prediction result is:
    {result}

    Explain clearly in simple and short terms why this email is spam or not spam.
    """

    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        return response.json()["candidates"][0]["content"]["parts"][0]["text"]
    else:
        return f"API Error: {response.status_code} - {response.text}"