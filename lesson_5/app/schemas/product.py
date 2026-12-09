
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# Data required when creating a product
class ProductCreate(BaseModel):

    name: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0)
    quantity: int = Field(ge=0)


# Data required when replacing a complete product
class ProductReplace(BaseModel):

    name: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0)
    quantity: int = Field(ge=0)


# Data for updating selected fields
class ProductUpdate(BaseModel):

    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: Decimal | None = Field(default=None, gt=0)
    quantity: int | None = Field(default=None, ge=0)


# Data returned by the API
class ProductResponse(BaseModel):

    id: int
    name: str
    price: Decimal
    quantity: int

    model_config = ConfigDict(from_attributes=True)
#from_attributes=True allows Pydantic to read values directly from SQLAlchemy objects.