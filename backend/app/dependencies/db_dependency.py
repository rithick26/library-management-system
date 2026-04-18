from app.database import get_db


# Re-export DB dependency (for cleaner imports)
def get_db_dependency():
    return get_db()