
from sqlalchemy import Column, Integer, String, Numeric

from app.database import Base
#We're importing it because every SQLAlchemy ORM model inherits from Base.

class Product(Base):

    # Name of the existing MySQL table
    __tablename__ = "products"

    # Table columns
    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    price = Column(Numeric(10, 2), nullable=False)

    quantity = Column(Integer, nullable=False)
