import requests
from config import IBM_API_KEY, IBM_PROJECT_ID, IBM_URL


def get_access_token():
    url = "https://iam.cloud.ibm.com/identity/token"

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {
        "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
        "apikey": IBM_API_KEY
    }

    response = requests.post(url, headers=headers, data=data)

    response.raise_for_status()

    return response.json()["access_token"]


def analyze_waste(waste_item):

    access_token = get_access_token()

    url = f"{IBM_URL}/ml/v1/text/chat?version=2023-05-29"

    body = {
        "project_id": IBM_PROJECT_ID,
        "model_id": "meta-llama/llama-3-3-70b-instruct",
        "messages": [
            {
                "role": "system",
                "content": (
    "You are a Smart Waste Intelligence Agent.\n"
"Analyze the waste item and answer EXACTLY in this format:\n\n"

"Waste Item: <item>\n\n"
"Waste Category: <category>\n\n"
"Environmental Impact: <impact>\n\n"
"Proper Disposal Method: <method>\n\n"
"Recycling Recommendation: <recommendation>\n\n"
"Sustainability Score: <score>/10\n\n"
"Interesting Fact: <fact>\n\n"

"Do NOT use markdown, asterisks (**), bullets, or numbering."
)
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": waste_item
                    }
                ]
            }
        ],
        "temperature": 0,
        "max_tokens": 500
    }

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    response = requests.post(url, headers=headers, json=body)

    if response.status_code != 200:
        raise Exception(response.text)

    data = response.json()

    return {
        "item": waste_item,
        "analysis": data["choices"][0]["message"]["content"]
    }