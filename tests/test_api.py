from http.client import responses
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_root_endpoint():
     response = client.get("/")

     assert response.status_code == 200
     assert response.json()["status"] == "running"

def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_customer_billing():
    response = client.get("/customer/CUST-1001/billing")

    assert response.status_code == 200

    data = response.json()

    assert data["customer_id"] == "CUST-1001"
    assert data["outstanding_amount_lkr"] == 1490
    assert data["payment_status"] == "unpaid"

def test_customer_data():
    response = client.get("/customer/CUST-1001/data")

    assert  response.status_code == 200

    data = response.json()

    assert data["used_gb"] == 18
    assert data ["remaining_gb"] == 12

def test_customer_package():
    response = client.get("/customer/CUST-1001/package")

    assert response.status_code == 200

    data = response.json()

    assert  data["package_name"] == "Smart 1490"
    assert data["monthly_data_gb"] == 30

def test_unknown_customer():
    response = client.get("/customer/CUST-9999/package")

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "Customer CUST-9999 was not found."
    )


