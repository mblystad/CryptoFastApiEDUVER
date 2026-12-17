from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import make_url
from app.core.config import settings  # We'll define this in Step 4

demo_mode = make_url(settings.SQLALCHEMY_DATABASE_URI).get_backend_name() == "sqlite"

engine = create_engine(
    settings.SQLALCHEMY_DATABASE_URI,  # This will typically be a PostgreSQL connection string
    pool_pre_ping=True,
    execution_options={"schema_translate_map": {"reporting_schema": None}} if demo_mode else {},
)

# Create a sessionmaker factory bound to the engine
# A session is the primary way we interact with the database (e.g., querying, inserting)
SessionLocal = sessionmaker(
    autocommit=False,  # We'll manage commits manually (recommended)
    autoflush=False,   # Disable autoflush to avoid unintended writes
    bind=engine        # Bind the session to the engine created above
)
