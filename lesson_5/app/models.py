
from sqlalchemy import Column, Integer, String, Numeric

from app.database import Base
#We're importing it because every SQLAlchemy ORM model inherits from Base.

class Product(Base):#means our Product class inherits from the SQLAlchemy declarative base.

    # Name of the existing MySQL table
    #It tells SQLAlchemy which database table this class represents.
    __tablename__ = "products"

    # Table columns
    id = Column(Integer, primary_key=True, index=True)
#index=True : Requests an index for the column
# An index helps the database locate records more efficiently for relevant queries.

    name = Column(String(100), nullable=False)

    price = Column(Numeric(10, 2), nullable=False)

    quantity = Column(Integer, nullable=False)
