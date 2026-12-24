import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.logging_config import setup_logging
from app.routers.products import router as product_router


# Initialize logging configuration
setup_logging()

# Create application logger
logger = logging.getLogger("app.main")

logger.info("Logging configuration initialized")


# Create FastAPI application
app = FastAPI(
    title="Product Management API",
    description="FastAPI backend connected to MySQL",
    version="1.0.0"
)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register product router
app.include_router(product_router)


@app.get("/")
def home():
    return {
        "message": "Product Management API is running!"
    }
