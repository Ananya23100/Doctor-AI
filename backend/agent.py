from backend.mcp.server import MCP_TOOLS
from backend.memory import SESSION_MEMORY
from backend.utils.calendar_service import create_calendar_event


def agent_router(user_prompt: str):
    text = user_prompt.lower()

    # 🔧 Hardcoded for demo (later LLM parsing)
    doctor = "Dr. Ahuja"
    date = "2026-01-22"

    # 🧠 SIMPLE TIME PARSING
    start_time = None
    end_time = None

    if "7 pm" in text:
        start_time = "19:00"
        end_time = "19:30"
    elif "6 pm" in text:
        start_time = "18:00"
        end_time = "18:30"
    elif "5 pm" in text:
        start_time = "17:00"
        end_time = "17:30"

    # ------------------------------------------------
    # 1️⃣ CHECK AVAILABILITY
    # ------------------------------------------------
    if "availability" in text:
        result = MCP_TOOLS["check_availability"]["handler"](
            doctor_name=doctor,
            date=date
        )

        # 🧠 Save context
        SESSION_MEMORY["doctor_name"] = doctor
        SESSION_MEMORY["date"] = date

        return {
            "message": f"Availability checked for {doctor} on {date}",
            "details": result
        }

    # ------------------------------------------------
    # 2️⃣ BOOK APPOINTMENT (AUTO CHECK)
    # ------------------------------------------------
    if "book" in text:
        if not start_time:
            return {
                "message": "Please specify a valid time (e.g. 5 PM, 6 PM, 7 PM)"
            }

        # 🔍 Auto availability check
        availability = MCP_TOOLS["check_availability"]["handler"](
            doctor_name=doctor,
            date=date
        )

        booked_slots = availability.get("booked_slots", [])
        requested_slot = f"{start_time} - {end_time}"

        # ❌ Slot already booked
        if requested_slot in booked_slots:
            return {
                "status": "failed",
                "message": f"{requested_slot} is already booked.",
                "booked_slots": booked_slots
            }

        # ✅ Slot free → Book in PostgreSQL
        booking = MCP_TOOLS["book_appointment"]["handler"](
            doctor_name=doctor,
            date=date,
            start_time=start_time,
            end_time=end_time,
            patient_email="patient@test.com",
            symptoms="fever"
        )

        if booking["status"] == "success":
            # 📅 Create Google Calendar Event
            calendar_event = create_calendar_event(
                doctor_name=doctor,
                date=date,
                start_time=start_time,
                end_time=end_time,
                patient_email="patient@test.com"
            )

            return {
                "status": "success",
                "message": "Appointment booked successfully",
                "calendar_event": calendar_event
            }

        return booking

    # ------------------------------------------------
    # FALLBACK
    # ------------------------------------------------
    return {
        "message": "I can help you check availability or book an appointment."
    }
