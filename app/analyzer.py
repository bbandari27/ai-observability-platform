import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_logs(log_text):
    prompt = f"""
    You are an SRE expert.

    Analyze the following logs:
    {log_text}

    Give:
    1. Incident summary
    2. Possible root cause
    3. Suggested fix
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content