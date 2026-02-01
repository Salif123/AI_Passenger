# File: database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# ⚠️ IMPORTANT: Replace 'root' and 'password' with YOUR MySQL username and password.
# Format: mysql+pymysql://USERNAME:PASSWORD@localhost:3306/DATABASE_NAME
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:mysqlserver123@localhost:3306/passenger_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_size=10,       # Handle 10 concurrent connections
    max_overflow=20     # Allow spikes up to 20
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()