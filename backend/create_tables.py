from backend.database import engine, Base
from backend.models_pg import Appointment

Base.metadata.create_all(bind=engine)
print("✅ Tables created successfully")
