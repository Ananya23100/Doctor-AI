from datetime import datetime, timedelta
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]

def create_calendar_event(
    doctor_name: str,
    date: str,
    start_time: str,
    end_time: str,
    patient_email: str
):
    creds = None

    if os.path.exists("backend/token.json"):
        creds = Credentials.from_authorized_user_file(
            "backend/token.json", SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "backend/credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("backend/token.json", "w") as token:
            token.write(creds.to_json())

    service = build("calendar", "v3", credentials=creds)

    start_dt = datetime.fromisoformat(f"{date}T{start_time}")
    end_dt = datetime.fromisoformat(f"{date}T{end_time}")

    event = {
        "summary": f"Appointment with {doctor_name}",
        "description": f"Patient: {patient_email}",
        "start": {
            "dateTime": start_dt.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end_dt.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
        "attendees": [
            {"email": patient_email}
        ],
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event,
        sendUpdates="all"
    ).execute()

    return {
        "event_id": created_event["id"],
        "event_link": created_event["htmlLink"]
    }
