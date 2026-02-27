from app.database import SessionLocal
from app.models import Ward

db = SessionLocal()

try:
    wards = db.query(Ward).limit(5).all()
    print("Query successful:", wards)
finally:
    db.close()