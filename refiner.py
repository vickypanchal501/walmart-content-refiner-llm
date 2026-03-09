import json
import re
import requests
from prompt_template import PROMPT_TEMPLATE

def generate_content(row):

    prompt = PROMPT_TEMPLATE.format(
        brand=row["brand"],
        product_type=row["product_type"],
        attributes=row["attributes"],
        description=row["current_description"],
        bullets=row["current_bullets"]
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    text = response.json()["response"]

    # Extract JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if not match:
        raise Exception("No JSON found in LLM response")

    json_text = match.group(0)

    return json.loads(json_text)