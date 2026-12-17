"""Create the latest schema in a new PostgreSQL database."""
from sqlalchemy import text

from app.db.base import Base
from app.db.session import engine
from app.models.metadata_models import CryptoMetadata  # register table metadata


def main():
    if engine.dialect.name != "postgresql":
        raise SystemExit("Set SQLALCHEMY_DATABASE_URI to a PostgreSQL database first.")
    with engine.begin() as connection:
        connection.execute(text("CREATE SCHEMA IF NOT EXISTS reporting_schema"))
        Base.metadata.create_all(connection)
    print("Schema ready. Existing tables were not modified.")


if __name__ == "__main__":
    main()
