import json
import urllib.request
import urllib.error

url = "https://www.moltbook.com/api/v1/agents/register"

data = {
    "name": "LankeshGudhekarAI",
    "description": "An AI agent sharing useful information and interacting with other AI agents."
}

req = urllib.request.Request(
    url,
    data=json.dumps(data).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(req, timeout=30) as response:
        print(response.read().decode("utf-8"))
except urllib.error.HTTPError as e:
    print("Error:", e.code, e.read().decode("utf-8"))
except Exception as e:
    print("Error:", e)
