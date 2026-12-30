import json
from pathlib import Path


# Locate the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate the synthetic customer database.
CUSTOMER_DATA_FILE = PROJECT_ROOT / "data" / "customers.json"


class CustomerNotFoundError(Exception):
    """Raised when a customer ID does not exist."""
    pass

def load_customers():
    """Load customer records from the JSON file"""
    with CUSTOMER_DATA_FILE.open("r",encoding="utf-8") as file:
        data = json.load(file)
        
    return data["customers"]

def find_customer(customer_id: str):
    """Find a customer using their unique customer ID."""
    
    customers = load_customers()
    
    for customer in customers:
        if customer["customer_id" ] == customer_id:
            return customer
        
    raise CustomerNotFoundError(
        f"Customer {customer_id} was not found."
    )
            
def get_customer_billing(customer_id: str):
    """ retrieve billing info for a customer."""
    
    customer = find_customer(customer_id)
    
    return {
        "customer_id": customer["customer_id"],
        "name": customer["name"],
        **customer["billing"],
    }
    
def get_data_balance(customer_id: str):
    """retrieve mobile data usage for a customer"""
    
    customer = find_customer(customer_id)
    
    return{
        "customer_id":customer["customer_id"],
        "name":customer["name"],
        **customer["data_usage"],
    }
    
    
def get_customer_package(customer_id: str):
    """ retrieve the active package for a customer"""
    
    customer = find_customer(customer_id)
    
    return{
        "customer_id":customer["customer_id"],
        "name":customer["name"],
        **customer["package"],
    }