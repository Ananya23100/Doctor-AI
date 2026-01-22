from backend.mcp.server import MCP_TOOLS

def get_llm_tools():
    return [

        # ----------------------------------
        # 1️⃣ CHECK DOCTOR AVAILABILITY
        # ----------------------------------
        {
            "type": "function",
            "function": {
                "name": "check_availability",
                "description": MCP_TOOLS["check_availability"]["description"],
                "parameters": {
                    "type": "object",
                    "properties": {
                        "doctor_name": {
                            "type": "string",
                            "description": "Doctor name (e.g. Dr. Ahuja)"
                        },
                        "date": {
                            "type": "string",
                            "description": "Date in YYYY-MM-DD format"
                        }
                    },
                    "required": ["doctor_name", "date"]
                }
            }
        },

        # ----------------------------------
        # 2️⃣ BOOK APPOINTMENT (PostgreSQL)
        # ----------------------------------
        {
            "type": "function",
            "function": {
                "name": "book_appointment",
                "description": MCP_TOOLS["book_appointment"]["description"],
                "parameters": {
                    "type": "object",
                    "properties": {
                        "doctor_name": {
                            "type": "string"
                        },
                        "date": {
                            "type": "string",
                            "description": "YYYY-MM-DD"
                        },
                        "start_time": {
                            "type": "string",
                            "description": "HH:MM (24 hour format)"
                        },
                        "end_time": {
                            "type": "string",
                            "description": "HH:MM (24 hour format)"
                        },
                        "patient_email": {
                            "type": "string"
                        },
                        "symptoms": {
                            "type": "string"
                        }
                    },
                    "required": [
                        "doctor_name",
                        "date",
                        "start_time",
                        "end_time",
                        "patient_email"
                    ]
                }
            }
        },

        # ----------------------------------
        # 3️⃣ CREATE GOOGLE CALENDAR EVENT
        # ----------------------------------
        {
            "type": "function",
            "function": {
                "name": "create_calendar_event",
                "description": "Create a Google Calendar event for the booked appointment",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "summary": {
                            "type": "string",
                            "description": "Event title"
                        },
                        "description": {
                            "type": "string"
                        },
                        "start_datetime": {
                            "type": "string",
                            "description": "ISO format datetime"
                        },
                        "end_datetime": {
                            "type": "string",
                            "description": "ISO format datetime"
                        },
                        "attendee_email": {
                            "type": "string"
                        }
                    },
                    "required": [
                        "summary",
                        "start_datetime",
                        "end_datetime",
                        "attendee_email"
                    ]
                }
            }
        },

        # ----------------------------------
        # 4️⃣ SEND EMAIL CONFIRMATION
        # ----------------------------------
        {
            "type": "function",
            "function": {
                "name": "send_email_confirmation",
                "description": "Send appointment confirmation email to patient",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "to_email": {
                            "type": "string"
                        },
                        "subject": {
                            "type": "string"
                        },
                        "body": {
                            "type": "string"
                        }
                    },
                    "required": [
                        "to_email",
                        "subject",
                        "body"
                    ]
                }
            }
        }
    ]
