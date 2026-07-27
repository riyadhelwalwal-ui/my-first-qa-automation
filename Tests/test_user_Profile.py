import pytest

def get_user_data():
    return {"username": "Riyadh_QA", "Role": "Premium", "balance": 1500, "status": "Aktiv"}


#_______________________________________________
@pytest.fixture
def carrunt_user():
    return get_user_data()

#________________________________________________

# username test

def test_username_strat(carrunt_user):
    assert carrunt_user["username"].startswith("Riyadh")

# status test

def test_user_status(carrunt_user):
    assert carrunt_user["status"] == "Aktiv"

#balance test

def test_user_balance(carrunt_user):
    assert carrrunt_user["balance"] == 1500