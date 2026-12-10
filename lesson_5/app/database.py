
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")


# f literal allows to insert varialbles directly inside the String
# 
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)#PyMySql is a Python Databsae Driver that allows Python applications to communicate with MySql


engine = create_engine(
    DATABASE_URL,
    echo=True#It enables SQL statement logging.
)

SessionLocal = sessionmaker(#sessionmaker() is a factory that creates SQLAlchemy Session objects using a predefined configuration.
    autocommit=False,
    autoflush=False,#This disables automatic flushing before queries and certain other operations.
    bind=engine
)

Base = declarative_base()#This creates a declarative base class for defining SQLAlchemy ORM models.

#our database models inherit from Base
# Database dependency for FastAPI
def get_db():#A database session is created.

    db = SessionLocal()#Here We create a New Session

    try:
        yield db#yield db provides that session to the API endpoint.

    finally:
        db.close()
