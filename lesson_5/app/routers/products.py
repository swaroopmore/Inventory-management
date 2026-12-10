
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product

from app.schemas.product import (
    ProductCreate,
    ProductReplace,
    ProductUpdate,
    ProductResponse
)


router = APIRouter(
    prefix="/products",#This adds a common URL prefix to every endpoint registered on this router.
    tags=["Products"]#Tags organize endpoints into groups in Swagger UI.
)

#response_model tell what Structure the Outgoing Response Should Follow
# GET: Retrieve all products
@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    statement = select(Product)#Build a SQLAlchemy Select Statement that Requests Product Objects

    products = db.scalars(statement).all()#Executes The statement and Selects The First Selected Element From Each Result Row
    #all() : Retrives All Remaining Result into Python List

    return products


# GET: Retrieve one product
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# POST: Create a product
@router.post("/", response_model=ProductResponse, status_code=201)
def create_product(
    product_data: ProductCreate,#Schema Validation using Pydantic
    db: Session = Depends(get_db)#Dependency Injection: Provides a DataBase Session to the Endpoint
):
# When a request comes to this particular endpoint , It Creates a Python Object using SQLAlchemy
#SQLAlchemy Allows us to interact with The DataBase using The Python Objects Instead of Writing SQL Queries

    new_product = Product(
        name=product_data.name,
        price=product_data.price,
        quantity=product_data.quantity
    )
# In this Step SQLAlchemy Communicates With The DataBase.
# It Is Done Using Object Relational Mapping 
    try:
        db.add(new_product)
        db.commit()#Commits the current database transaction.
        db.refresh(new_product)#This Reloads The Object From DataBAse
#The actual database change occurs when the transaction is flushed and committed.
        return new_product

    except Exception:
        db.rollback()
        raise


# PUT: Replace the complete product
@router.put("/{product_id}", response_model=ProductResponse)
def replace_product(
    product_id: int,
    product_data: ProductReplace,
    db: Session = Depends(get_db)#Tells FastAPI to execute a dependency.
):

    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    try:
        product.name = product_data.name
        product.price = product_data.price
        product.quantity = product_data.quantity

        db.commit()
        db.refresh(product)#This Reloads The Object From the Database
        # Because Mysql may Have generated values Such as the Auto-increment ID


        return product

    except Exception:
        db.rollback()
        raise


# PATCH: Update selected fields
@router.patch("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db)
):

    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    changes = product_data.model_dump(exclude_unset=True)

    try:
        for key, value in changes.items():

            if value is not None:
                setattr(product, key, value)

        db.commit()
        db.refresh(product)

        return product

    except Exception:
        db.rollback()# Cancels the current uncommitted transaction and returns the Session to a usable state
        raise


# DELETE: Delete a product
@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    try:
        db.delete(product)
        db.commit()

        return {
            "message": "Product deleted successfully"
        }

    except Exception:
        db.rollback()
        raise
# A serevr is an Software That Listens for Incoming requests and send responses
# ASGI Asynchronous Server Gateway Interface
# ASGI Allows Pyhton Web Servers to Communicate with Python Web Applications
#Uvicorn Starts The ASGI Server
#main: Python Module
# app : FastAPi Instatance inside main.py
# -- reolad Restarts The Server When Development File Changes

# FASTAPI is a Framework and Uvicorn is a ASGI Server
# FastAPi defines The Endpoints and Uvicorn Runs The Application
# Fast APi Provides Routing while Uvicorn Communicate swith The Application


#Flush() #Sending Pending Changes from the Session to the Database without Commiting The Transaction

#One important detail: after a successful commit, a later rollback cannot undo that already committed transaction. You would need a new transaction to reverse the change.