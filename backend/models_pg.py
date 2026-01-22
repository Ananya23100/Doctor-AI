from sqlalchemy import Column, Integer, String, Date, Time
from backend.database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String, index=True)
    patient_email = Column(String)
    date = Column(Date)
    start_time = Column(Time)
    end_time = Column(Time)
    symptoms = Column(String)
    status = Column(String)
