from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from fastapi.middleware.cors import CORSMiddleware
#Base model is used to define data Schemas
#Field is used to define validation rules
#Pydantic is a Pyhton Library used for Data Validation and Dat Parsing 
# It Makes Sure That The Data sent by the Client is in expected Format
# we can use Pydantic to reject the Invalid Data Comming From the Frontend


#Creating the FastAPI Application
app=FastAPI(title="Product Management API")
#app stores our FastAPI APPlication
#Our API routes will be registerd with This Apllication


#Temporary in-memory database
products = [
    {
        "id": 1,
        "name": "Dell Laptop",
        "price": 55000,
        "quantity": 10
    },
    {
        "id": 2,
        "name": "HP Keyboard",
        "price": 1500,
        "quantity": 20
    }
]

class ProductCreate(BaseModel):#BaseModel Inherits from Python's BaseModel
    name:str
    price:float=Field(gt=0)#Field Defines additional Validation
    quantity: int=Field(ge=0)


class ProductReplace(BaseModel):
    name:str
    price:float=Field(gt=0)
    quantity:int =Field(ge=0)


class ProductUpdate(BaseModel):
    name: str | None=None #None means the value can be absent or null.
    price:float | None=Field(default=None ,gt=0)
    quantity:int | None=Field(default=None, ge=0)


@app.get("/products")#decorater tells fastapi how to connect an Http request to a Python
def get_products():
    return products


@app.get("/products/{id}")#{id} is the Path Parameter
def get_product(id:int):

    for product in products:
        if product["id"]== id:
            return product


    raise HTTPException(status_code=404,detail="Product Not Found")


#POST – Create a new product
@app.post("/products", status_code=201)
def create_product(product: ProductCreate):#FastAPI understands that the incoming JSON request body must be validated using our ProductCreate schema.

    new_product = {
        "id": max((p["id"] for p in products), default=0) + 1,
        **product.model_dump()
    }#This is a generator expression that retrieves the ID from each product.
#model_dump() converts the Pydantic object into a normal Python dictionary.
    products.append(new_product)

    return {
        "message": "Product created successfully",
        "product": new_product
    }


#PUT – Replace the complete product

@app.put("/products/{product_id}")
def replace_product(
    product_id: int,
    updated_product: ProductReplace
):

    for index, product in enumerate(products):
        if product["id"] == product_id:

            replacement = {
                "id": product_id,
                **updated_product.model_dump()
            }# This creates a new dictionary with the existing ID and all the newly supplied product fields.

            products[index] = replacement

            return {
                "message": "Product replaced successfully",
                "product": replacement
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@app.patch("/products/{product_id}")
def update_product(
    product_id: int,
    updated_data: ProductUpdate
):

    for product in products:
        if product["id"] == product_id:

            changes = updated_data.model_dump(
                exclude_unset=True
            )

            for key, value in changes.items():
                if value is not None:
                    product[key] = value

            return {
                "message": "Product updated successfully",
                "product": product
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


app.add_middleware(
    CORSMiddleware,allow_origins=[#	Specifies allowed frontend origins
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,#Allows credentials in cross-origin requests
    allow_methods=["*"],#Allows all HTTP methods
    allow_headers=["*"]#	Allows all request headers
)