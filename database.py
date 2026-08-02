from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os

# Set DATABASE_URL in a local .env file (not committed) — see README
URL_DATABASE = os.getenv("DATABASE_URL", "postgresql://postgres:urpassword@localhost:5432/ur_db_name")

engine = create_engine(URL_DATABASE)
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
