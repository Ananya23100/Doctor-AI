from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from backend.agent import agent_router
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import date, time

from backend.database import SessionLocal
from backend.models_pg import Appointment


app = FastAPI(title="Doctor AI Assistant")

@app.get("/")
def root():
    return {"status": "FastAPI + PostgreSQL running"}

@app.post("/chat")
def chat(prompt: str):
    return agent_router(prompt)
class BookingRequest(BaseModel):
    doctor_name: str
    date: date
    start_time: time
    end_time: time
    patient_email: str
    symptoms: str | None = None
@app.post("/book-appointment")
def book_appointment(data: BookingRequest):
    db = SessionLocal()

    # 1️⃣ Slot already booked?
    existing = db.query(Appointment).filter(
        Appointment.doctor_name == data.doctor_name,
        Appointment.date == data.date,
        Appointment.start_time == data.start_time,
        Appointment.status == "booked"
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Slot already booked")

    # 2️⃣ Create appointment
    appointment = Appointment(
        doctor_name=data.doctor_name,
        patient_email=data.patient_email,
        date=data.date,
        start_time=data.start_time,
        end_time=data.end_time,
        symptoms=data.symptoms,
        status="booked"
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return {
        "status": "success",
        "message": "Appointment booked successfully",
        "appointment_id": appointment.id
    }


