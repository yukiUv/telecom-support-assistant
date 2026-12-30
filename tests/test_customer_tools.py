import pytest

from app.tools.customer_tools import (
    get_customer_billing,
    get_data_balance,
    get_customer_package,
    CustomerNotFoundError,
)

def test_customer_billing():
    result = get_customer_billing("CUST-1001")
    
    assert result["outstanding_amount_lkr"] == 1490
    assert result["payment_status"] == "unpaid"
    

def test_customer_data_balance():
    result = get_data_balance("CUST-1001")
    
    assert result["used_gb"] == 18
    assert result["remaining_gb"]== 12
    
def test_customer_package():
    result = get_customer_package("CUST-1001")
    
    assert result["package_name"]== "Smart 1490"
    assert result["monthly_data_gb"] == 30
    
    
def test_unknown_customer():
    with pytest.raises(CustomerNotFoundError):
        get_customer_billing("CUST-9999")