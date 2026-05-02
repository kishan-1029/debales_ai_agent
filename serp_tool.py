import requests
import os

def search_serp(query):
    url = "https://google.serper.dev/search"

    headers = {
        "X-API-KEY": os.getenv("SERP_API_KEY"),
        "Content-Type": "application/json"
    }

    res = requests.post(url, headers=headers, json={"q": query})
    data = res.json()

    results = []
    for item in data.get("organic", [])[:3]:
        results.append(item.get("snippet", ""))

    return "\n".join(results)