from fastapi import FastAPI,HTTPException


from app.tools.customer_tools import  (
CustomerNotFoundError,
get_customer_package,
get_customer_billing,
get_data_balance,
)


app = FastAPI(
    title = "Telecom Support Assistant",
    description=(
        "A multilingual AI assistant for telecom "
        "billing, data, and package support."
    ),
    version="0.1.0",
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Telecom Support Assistant",
        "support_languages":[
            "English",
            "Sinhala",
            "Singlish",
        ],
        "status": "running",
    }
    
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": app.title,
        "Version": app.version,
    }

def handle_customer_lookup(lookup_function,customer_id: str):
    """Execute a customer lookup and handle missing customers"""

    try:
        return lookup_function(customer_id)
    except CustomerNotFoundError:
        raise HTTPException(
            status_code=404,
            detail=f"Customer {customer_id} was not found.",
        )
@app.get("/customer/{customer_id}/billing")
def customer_billing(customer_id: str):
    return handle_customer_lookup(
        get_customer_billing,
        customer_id,
    )

@app.get("/customer/{customer_id}/data")
def customer_data(customer_id: str):
    return handle_customer_lookup(
        get_data_balance,
        customer_id,
    )

@app.get("/customer/{customer_id}/package")
def customer_package(customer_id: str):
    return handle_customer_lookup(
        get_customer_package,
        customer_id,
    )