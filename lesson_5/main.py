
from fastapi import FastAPI,Request
from fastapi.middleware.cors import CORSMiddleware

from app.routers.products import router as Router

import time


# Create FastAPI application
app = FastAPI(
    title="Product Management API",
    description="FastAPI backend connected to MySQL",
    version="1.0.0"
)


@app.middleware("http")#Registers an HTTP middleware function.
async def process_request(request: Request, call_next):
# request contains the incoming HTTP request.
# call_next passes control to the next middleware or application handling stage.
   
    start_time = time.time()#Records the time before the request is processed.

    response = await call_next(request)# It passes the request onward and waits for the downstream processing to produce a response

    end_time = time.time()# Records the time after downstream request processing.

    execution_time = end_time - start_time

    print("Request URL:", request.url)
    print("Execution Time:", execution_time)

    return response

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",# both These origins Refer to the Same origin ie your Local Computer
        "http://localhost:5500"
    ],
    allow_credentials=True,#Credentials Include Cookies, Http Authentication Credentials
    allow_methods=["*"],# Specifies Which Http Methods are Permitted for Cross-Origin Request
    allow_headers=["*"] #Specifies Which Request Headers are allowded

)


# Register product routes
app.include_router(Router)


@app.get("/")
def home():

    return {
        "message": "Product Management API is running!"
    }
