from datetime import datetime
from backend.database import SessionLocal
from backend.models_pg import Appointment

# -------------------------------
# CHECK AVAILABILITY TOOL
# -------------------------------
def check_availability_tool(doctor_name: str, date: str):
    db = SessionLocal()
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()

        appointments = (
            db.query(Appointment)
            .filter(
                Appointment.doctor_name == doctor_name,
                Appointment.date == date_obj,      # ✅ FIXED
                Appointment.status == "booked"
            )
            .all()
        )

        booked_slots = [
            f"{a.start_time} - {a.end_time}" for a in appointments
        ]

        return {
            "doctor": doctor_name,
            "date": date,
            "booked_slots": booked_slots
        }

    finally:
        db.close()


# -------------------------------
# BOOK APPOINTMENT TOOL
# -------------------------------
def book_appointment_tool(
    doctor_name: str,
    date: str,
    start_time: str,
    end_time: str,
    patient_email: str,
    symptoms: str = ""
):
    db = SessionLocal()
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
        start_time_obj = datetime.strptime(start_time, "%H:%M").time()
        end_time_obj = datetime.strptime(end_time, "%H:%M").time()

        existing = (
            db.query(Appointment)
            .filter(
                Appointment.doctor_name == doctor_name,
                Appointment.date == date_obj,
                Appointment.start_time == start_time_obj,
                Appointment.status == "booked"
            )
            .first()
        )

        if existing:
            return {
                "status": "failed",
                "message": "Slot already booked"
            }

        appointment = Appointment(
            doctor_name=doctor_name,
            patient_email=patient_email,
            date=date_obj,
            start_time=start_time_obj,
            end_time=end_time_obj,
            symptoms=symptoms,
            status="booked"
        )

        db.add(appointment)
        db.commit()

        return {
            "status": "success",
            "message": "Appointment booked successfully"
        }

    finally:
        db.close()
