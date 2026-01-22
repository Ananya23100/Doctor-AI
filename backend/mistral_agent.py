import os
from mistralai.client import MistralClient

from backend.mcp.server import MCP_TOOLS
from backend.memory import SESSION_MEMORY

client = MistralClient(api_key=os.getenv("MISTRAL_API_KEY"))

def mistral_agent(user_prompt: str):
    response = client.chat(
        model="mistral-small",
        messages=[
            {"role": "system", "content": "You are a doctor appointment assistant."},
            {"role": "user", "content": user_prompt}
        ]
    )

    text = response.choices[0].message.content.lower()

    # 🧠 agent reasoning + memory
    if "availability" in text:
        SESSION_MEMORY["doctor_name"] = "Dr. Ahuja"
        SESSION_MEMORY["date"] = "2026-01-22"

        return MCP_TOOLS["check_availability"]["handler"](
            doctor_name="Dr. Ahuja",
            date="2026-01-22"
        )

    if "book" in text:
        return MCP_TOOLS["book_appointment"]["handler"](
            doctor_name=SESSION_MEMORY.get("doctor_name"),
            date=SESSION_MEMORY.get("date"),
            start_time="19:00",
            end_time="19:30",
            patient_email="patient@test.com",
            symptoms="fever"
        )

    return {"message": text}
